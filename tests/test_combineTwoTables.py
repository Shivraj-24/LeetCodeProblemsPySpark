'''
175. Combine Two Tables

Example 1:

Input:
Person table:
+----------+----------+-----------+
| personId | lastName | firstName |
+----------+----------+-----------+
| 1        | Wang     | Allen     |
| 2        | Alice    | Bob       |
+----------+----------+-----------+
Address table:
+-----------+----------+---------------+------------+
| addressId | personId | city          | state      |
+-----------+----------+---------------+------------+
| 1         | 2        | New York City | New York   |
| 2         | 3        | Leetcode      | California |
+-----------+----------+---------------+------------+
Output:
+-----------+----------+---------------+----------+
| firstName | lastName | city          | state    |
+-----------+----------+---------------+----------+
| Allen     | Wang     | Null          | Null     |
| Bob       | Alice    | New York City | New York |
+-----------+----------+---------------+----------+
Explanation:
There is no address in the address table for the personId = 1 so we return null in their city and state.
addressId = 1 contains information about the address of personId = 2.
'''

import pytest

from pyspark.sql.types import *
from src.combineTwoTables import combine
from pyspark.testing.utils import assertDataFrameEqual

@pytest.mark.parametrize(
    "person_data, address_data, expected, person_df_schema, address_df_schema, expected_schema",
    [
        # Test Case 1
        (
            [(1, 'Wang', 'Allen'), (2, 'Alice', 'Bob')],
            [(1, 2, 'New York City', 'New York'), (2, 3, 'LeetCode', 'California')],
            [('Allen', 'Wang', None, None), ('Bob', 'Alice', 'New York City', 'New York')],
            StructType([
                StructField("personId", IntegerType(), False),
                StructField("lastName", StringType(), True),
                StructField("firstName", StringType(), True)
            ]),
            StructType([
                StructField("addressId", IntegerType(), False),
                StructField("personId", IntegerType(), False),
                StructField("city", StringType(), True),
                StructField("state", StringType(), True)
            ]),
            StructType([
                StructField("firstName", StringType(), False),
                StructField("lastName", StringType(), False),
                StructField("city", StringType(), True),
                StructField("state", StringType(), True)
            ])
        ),

        # Test Case 2
        (
            [(5, 'Wang', 'Allen'), (10, 'Alice', 'Bob'), (1, None, None)],
            [(1, 2, 'New York City', 'New York'), (2, 3, 'LeetCode', 'California')],
            [('Allen', 'Wang', None, None), ('Bob', 'Alice', None, None), (None, None, None, None)],
            StructType([
                StructField("personId", IntegerType(), False),
                StructField("lastName", StringType(), True),
                StructField("firstName", StringType(), True)
            ]),
            StructType([
                StructField("addressId", IntegerType(), False),
                StructField("personId", IntegerType(), False),
                StructField("city", StringType(), True),
                StructField("state", StringType(), True)
            ]),
            StructType([
                StructField("firstName", StringType(), True),
                StructField("lastName", StringType(), True),
                StructField("city", StringType(), True),
                StructField("state", StringType(), True)
            ])
        )
    ]
)
def test_combineTwoTables(spark, person_data, person_df_schema, address_data, address_df_schema, expected, expected_schema):
    person_df = spark.createDataFrame(person_data, person_df_schema)
    address_df = spark.createDataFrame(address_data, address_df_schema)
    expected_df = spark.createDataFrame(expected, expected_schema)

    result_df = combine(person_df, address_df)
    result_df.show()
    assertDataFrameEqual(result_df, expected_df, checkRowOrder=False)


