'''
181. Employees Earning More Than Their Managers

Example 1:

Input:
Employee table:
+----+-------+--------+-----------+
| id | name  | salary | managerId |
+----+-------+--------+-----------+
| 1  | Joe   | 70000  | 3         |
| 2  | Henry | 80000  | 4         |
| 3  | Sam   | 60000  | Null      |
| 4  | Max   | 90000  | Null      |
+----+-------+--------+-----------+
Output:
+----------+
| Employee |
+----------+
| Joe      |
+----------+
Explanation: Joe is the only employee who earns more than his manager.
'''

import pytest

from src.employeeEarnsMoreThanManager import findEmployee
from pyspark.sql.types import *
from pyspark.testing.utils import assertDataFrameEqual

@pytest.mark.parametrize(
    "employee_data, expected, employee_df_schema, expected_schema",
    [
        # Test Case 1
        (
            [(1, 'Joe', 70000, 3), (2, 'Henry', 80000, 4), (3, 'Sam', 60000, None), (4, 'Max', 90000, None)],
            [('Joe',)],
            StructType([
                StructField("id", IntegerType(), False),
                StructField("name", StringType(), False),
                StructField("salary", IntegerType(), False),
                StructField("managerId", IntegerType(), True)
            ]),
            StructType([
                StructField("Employee", StringType(), False)
            ])
        ),

        # Test Case 2
        (
            [(1, 'Joe', 70000, 3), (2, 'Henry', 80000, 4), (3, 'Sam', 60000, None), (4, 'Max', 90000, 3)],
            [('Joe',), ('Max',)],
            StructType([
                StructField("id", IntegerType(), False),
                StructField("name", StringType(), False),
                StructField("salary", IntegerType(), False),
                StructField("managerId", IntegerType(), True)
            ]),
            StructType([
                StructField("Employee", StringType(), False)
            ])
        )
    ]
)
def test_findEmployee(spark, employee_data, employee_df_schema, expected, expected_schema):
    employee_df = spark.createDataFrame(employee_data, employee_df_schema)
    expected_df = spark.createDataFrame(expected, expected_schema)

    result_df = findEmployee(employee_df)
    result_df.show()
    assertDataFrameEqual(result_df, expected_df, checkRowOrder=False)
