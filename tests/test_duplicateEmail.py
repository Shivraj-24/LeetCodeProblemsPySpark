'''
182. Duplicate Emails

Example 1:

Input:
Person table:
+----+---------+
| id | email   |
+----+---------+
| 1  | a@b.com |
| 2  | c@d.com |
| 3  | a@b.com |
+----+---------+
Output:
+---------+
| Email   |
+---------+
| a@b.com |
+---------+
Explanation: a@b.com is repeated two times.

'''

import pytest

from src.duplicateEmail import findEmail
from pyspark.sql.types import *
from pyspark.testing.utils import assertDataFrameEqual

@pytest.mark.parametrize(
    "email_data, expected, email_df_schema, expected_schema",
    [
        # Test Case 1
        (
            [(1, 'a@b.com'), (2, 'c@d.com'), (3, 'a@b.com')],
            [('a@b.com',)],
            StructType([
                StructField("id", IntegerType(), False),
                StructField("email", StringType(), False),
            ]),
            StructType([
                StructField("Email", StringType(), False)
            ])
        ),

        # Test Case 2
        (
            [(1, 'asd@a.com'), (2, 'asd@a.com'), (3, 'asd@a.com'), (4, 'asd@a.com')],
            [('asd@a.com',)],
            StructType([
                StructField("id", IntegerType(), False),
                StructField("email", StringType(), False),
            ]),
            StructType([
                StructField("Email", StringType(), False)
            ])
        ),

        # Test Case 3
        (
            [(1, 'asd@a.com'), (2, 'asd@b.com'), (3, 'asd@c.com'), (4, 'asd@d.com')],
            [],
            StructType([
                StructField("id", IntegerType(), False),
                StructField("email", StringType(), False),
            ]),
            StructType([
                StructField("Email", StringType(), True)
            ])
        )
    ]
)
def test_findEmail(spark, email_data, email_df_schema, expected, expected_schema):
    email_df = spark.createDataFrame(email_data, email_df_schema)
    expected_df = spark.createDataFrame(expected, expected_schema)

    result_df = findEmail(email_df)
    result_df.show()
    assertDataFrameEqual(result_df, expected_df, checkRowOrder=False)