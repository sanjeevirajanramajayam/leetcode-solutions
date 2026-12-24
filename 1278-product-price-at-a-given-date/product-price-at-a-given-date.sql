# Write your MySQL query statement below
select a.product_id, new_price as price from products a join (
select product_id as product_id_2, max(change_date) as change_date_2 from Products where change_date <= "2019-08-16" group by product_id ) as b
on a.product_id = b.product_id_2 and a.change_date = b.change_date_2
union
select product_id, 10 as price from products where product_id not in (select product_id from Products where change_date <= "2019-08-16" )