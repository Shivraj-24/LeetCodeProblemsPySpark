'''
584. Find Customer Referee

Example 1:

Input:
Customer table:
+----+------+------------+
| id | name | referee_id |
+----+------+------------+
| 1  | Will | null       |
| 2  | Jane | null       |
| 3  | Alex | 2          |
| 4  | Bill | null       |
| 5  | Zack | 1          |
| 6  | Mark | 2          |
+----+------+------------+
Output:
+------+
| name |
+------+
| Will |
| Jane |
| Bill |
| Zack |
+------+
'''

import pytest
from src.findCustomerReferee import findCustomerReferee
from pyspark.testing import assertDataFrameEqual
from pyspark.sql.types import *


@pytest.mark.parametrize(
    "customer_data, expected, customer_df_schema, expected_schema",
    [
        # Test Case 1
        (
            [(1, 'Will', None), (2, 'Jane', None), (3, 'Alex', 2), (4, 'Bill', None), (5, 'Zack', 1), (6, 'Mark', 2)],
            [('Will', ), ('Jane', ), ('Bill', ), ('Zack', )],
            StructType([
                StructField("id", IntegerType(), False),
                StructField("name", StringType(), False),
                StructField("referee_id", IntegerType(), True),
            ]),
            StructType([
                StructField("name", StringType(), False)
            ])
        ),
    ]
)
def test_findCustomerReferee(spark, customer_data, customer_df_schema, expected, expected_schema):
    customer_df = spark.createDataFrame(customer_data,customer_df_schema)
    expected_df = spark.createDataFrame(expected, expected_schema)

    result_df = findCustomerReferee(customer_df)
    result_df.show()
    assertDataFrameEqual(result_df, expected_df, checkRowOrder=False)