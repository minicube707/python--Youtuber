import sqlite3
from datetime import datetime

# ---------------------
# Dataset
# https://www.kaggle.com/datasets/kaggle/reddit-comments-may-2015
# ---------------------

# Month of Reddit data to process (also names the output DB)
timeframe = '2015-05'
# Every N rows, drop unpaired rows and compact the DB
cleanup = 1000000
LIMITE = -1   # try ; -1 to handlde everything

# Source: raw Reddit comments; target: cleaned parent/reply pairs
source = sqlite3.connect('database.sqlite')
connection = sqlite3.connect('{}.db'.format(timeframe))
c = connection.cursor()

# Create the output table if it doesn't exist yet
def create_table():
    c.execute("""CREATE TABLE IF NOT EXISTS parent_reply
        (parent_id TEXT PRIMARY KEY, comment_id TEXT UNIQUE, parent TEXT,
         comment TEXT, subreddit TEXT, unix INT, score INT)""")

# Replace line breaks with a token and double quotes with single quotes
def format_data(data):
    return data.replace('\n', ' newlinechar ').replace('\r', ' newlinechar ').replace('"', "'")

# Keep only short, non-deleted comments
def acceptable(data):
    if len(data.split(' ')) > 50 or len(data) < 1:
        return False
    if len(data) > 1000:
        return False
    return data not in ('[deleted]', '[removed]')

# Return the text of the comment with this id, or False
def find_parent(pid):
    c.execute("SELECT comment FROM parent_reply WHERE comment_id = ? LIMIT 1", (pid,))
    result = c.fetchone()
    return result[0] if result else False

# Return the score of the reply already stored for this parent, or False
def find_existing_score(pid):
    c.execute("SELECT score FROM parent_reply WHERE parent_id = ? LIMIT 1", (pid,))
    result = c.fetchone()
    return result[0] if result else False

# Replace the stored reply of a parent with a better-scored one
def sql_insert_replace_comment(commentid, parentid, parent, comment, subreddit, time, score):
    c.execute("""UPDATE OR IGNORE parent_reply SET parent_id=?, comment_id=?, parent=?,
        comment=?, subreddit=?, unix=?, score=? WHERE parent_id=?""",
        (parentid, commentid, parent or None, comment, subreddit, int(time), score, parentid))

# Insert a new row (ignored if it already exists)
def sql_insert(commentid, parentid, parent, comment, subreddit, time, score):
    c.execute("INSERT OR IGNORE INTO parent_reply VALUES (?,?,?,?,?,?,?)",
        (parentid, commentid, parent or None, comment, subreddit, int(time), score))

if __name__ == '__main__':
    create_table()
    row_counter = 0
    paired_rows = 0

    rows = source.execute("""SELECT id, parent_id, body, created_utc, score, subreddit
                             FROM May2015 LIMIT ?""", (LIMITE,))

    for comment_id, full_parent_id, body, created_utc, score, subreddit in rows:
        row_counter += 1
        # Strip the 't1_'/'t3_' prefix from the parent id
        parent_id = full_parent_id.split('_')[1]
        body = format_data(body)
        parent_data = find_parent(parent_id)

        # Already have a reply for this parent: keep only the higher score
        existing_score = find_existing_score(parent_id)
        if existing_score:
            if score > existing_score and acceptable(body):
                sql_insert_replace_comment(comment_id, parent_id, parent_data, body,
                                           subreddit, created_utc, score)
        elif acceptable(body):
            if parent_data:
                # Parent is known: store a complete pair if the reply is good enough
                if score >= 2:
                    sql_insert(comment_id, parent_id, parent_data, body,
                               subreddit, created_utc, score)
                    paired_rows += 1
            else:
                # Parent unknown yet: store as a potential parent for later replies
                sql_insert(comment_id, parent_id, None, body,
                           subreddit, created_utc, score)

        # Periodic commit, progress log and cleanup
        if row_counter % 1000 == 0:
            connection.commit()
        if row_counter % 100000 == 0:
            print('Lines read: {}, pairs: {}, {}'.format(row_counter, paired_rows, datetime.now()))
        if row_counter % cleanup == 0:
            connection.commit()
            c.execute("DELETE FROM parent_reply WHERE parent IS NULL")
            connection.commit()
            c.execute("VACUUM")

    connection.commit()
    print('Finish')