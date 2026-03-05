base_salary = 5000000
allowance = 750000

bpjs = 0.02
tax = 0.05

gross_salary = base_salary + allowance

bpjs_cut = gross_salary * bpjs
tax_cut = gross_salary * tax

deductions = bpjs_cut + tax_cut

net_salary = gross_salary - deductions

print("Net salary received: Rp", net_salary)