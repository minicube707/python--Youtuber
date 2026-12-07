import sqlite3
import pandas as pd

timeframe = '2015-05'
connection = sqlite3.connect('{}.db'.format(timeframe))
# Index on time to speed up the paginated query
connection.execute("CREATE INDEX IF NOT EXISTS idx_unix ON parent_reply(unix)")

# Rows fetched per batch; the first batch becomes the test set
limit = 50000
last_unix = 0
cur_length = limit
test_done = False

# Page through pairs in chronological order
while cur_length == limit:
    df = pd.read_sql("""SELECT * FROM parent_reply WHERE unix > {} AND parent NOT NULL
        AND score > 0 ORDER BY unix ASC LIMIT {}""".format(last_unix, limit), connection)
    cur_length = len(df)
    if cur_length == 0:
        break
    last_unix = df.iloc[-1]['unix']

    # First batch -> test files, all later batches -> train files
    name = 'train' if test_done else 'test'
    # .from = parent comments (input), .to = replies (target)
    with open(name + '.from', 'a', encoding='utf8') as f:
        for content in df['parent']:
            f.write(content + '\n')
    with open(name + '.to', 'a', encoding='utf8') as f:
        for content in df['comment']:
            f.write(content + '\n')
    test_done = True