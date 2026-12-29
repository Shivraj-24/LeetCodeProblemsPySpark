'''
1757. Recyclable and Low Fat Products

Example 1:

Input:
Products table:
+-------------+----------+------------+
| product_id  | low_fats | recyclable |
+-------------+----------+------------+
| 0           | Y        | N          |
| 1           | Y        | Y          |
| 2           | N        | Y          |
| 3           | Y        | Y          |
| 4           | N        | N          |
+-------------+----------+------------+
Output:
+-------------+
| product_id  |
+-------------+
| 1           |
| 3           |
+-------------+
Explanation: Only products 1 and 3 are both low fat and recyclable.

'''

import pytest
from src.recyclableAndLowFatProducts import findProductId
from pyspark.testing import assertDataFrameEqual
from pyspark.sql.types import *


@pytest.mark.parametrize(
    "product_data, expected, product_df_schema, expected_schema",
    [
        # Test Case 1
        (
            [(0, 'Y', 'N'), (1, 'Y', 'Y'), (2, 'N', 'Y'), (3, 'Y', 'Y'), (4, 'N', 'N')],
            [(1, ), (3, )],
            StructType([
                StructField("product_id", IntegerType(), False),
                StructField("low_fats", StringType(), False),
                StructField("recyclable", StringType(), False),
            ]),
            StructType([
                StructField("product_id", IntegerType(), False)
            ])
        ),
    ]
)
def test_findProductId(spark, product_data, product_df_schema, expected, expected_schema):
    product_df = spark.createDataFrame(product_data,product_df_schema)
    expected_df = spark.createDataFrame(expected, expected_schema)

    result_df = findProductId(product_df)
    result_df.show()
    assertDataFrameEqual(result_df, expected_df, checkRowOrder=False)