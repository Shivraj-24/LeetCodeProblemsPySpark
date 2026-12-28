'''
181. Employees Earning More Than Their Managers

Table: Employee

+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| id          | int     |
| name        | varchar |
| salary      | int     |
| managerId   | int     |
+-------------+---------+
id is the primary key (column with unique values) for this table.
Each row of this table indicates the ID of an employee, their name, salary, and the ID of their manager.

Write a solution to find the employees who earn more than their managers.

Return the result table in any order.

'''

from pyspark.sql import functions as F, DataFrame


def findEmployee(df) -> DataFrame:
    employee_df = df.alias('e')
    manager_df = df.alias('m')

    self_df = employee_df.join(manager_df, F.col('e.managerId') == F.col('m.id'), how='inner')
    self_df = self_df.filter((F.col('e.salary') > F.col('m.salary'))).select(F.col('e.name').alias('Employee'))
    self_df.show()
    return self_df