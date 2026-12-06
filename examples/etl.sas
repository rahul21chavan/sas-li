data raw_orders;
  infile '/data/orders.csv' dlm=',' firstobs=2;
  input order_id customer_id amount;
run;

data orders_clean;
  set raw_orders(where=(amount > 0));
run;

data customer_orders;
  merge orders_clean crm.customers;
  by customer_id;
run;
