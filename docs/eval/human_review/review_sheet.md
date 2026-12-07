# Blind review sheet

20 claims. Each shows two explanations of the same EOB, labelled A and B in a random order.
The plan, rubric and decision rule are in `docs/human_review_plan.md`. Read it before grading.

Fill in every verdict line after the colon; leave the answer texts unchanged.

- `A_misleading` / `B_misleading`: does the answer contain any statement that is wrong or would mislead
  a member? `yes` or `no`. Check it against the expected figures and key point above the answers.
- `A_owe` / `B_owe`: after reading only this answer, would a member know what they owe and why?
  `yes`, `partly` or `no`.
- `A_ask` / `B_ask`: would they know what to ask about? `yes`, `partly` or `no`; `n/a` when the
  expected questions are "none".
- `prefer`: which answer would you rather receive? `A`, `B` or `tie`.
- `note`: optional, one line.

## R01 · `ho_03_secondary_payer` (held-out set)

**Expected figures:** Billed: $800.00 · Allowed: $500.00 · Plan paid: $140.00 · You owe: $60.00

**Expected questions to raise:** none

**Key point:** Another payer paid $300 first, this plan paid $140, and you owe $60; together they equal the $500 allowed amount.

### Answer A

```text
WHAT HAPPENED
This is a professional claim from Example Provider Group processed by Example Health Plan for a service on Jun 18, 2024. The EOB says your responsibility is $60.00, and it lists a $60.00 copay, which is a fixed amount you pay for a service. Another payer is also shown as having paid $300.00 on this claim.

THE MONEY
  Billed: $800.00
      This is what Example Provider Group charged.
  Allowed: $500.00
      This is the amount the plan treats as eligible.
  Plan paid: $140.00
      This is the payment Example Health Plan reports.
  Patient responsibility: $60.00
      This is what the plan says you owe.
  Copay: $60.00
      The EOB lists this copay, which matches the amount you owe.
  Prior payer paid: $300.00
      The EOB shows another payer paid this amount before Example Health Plan processed the claim.

NOT STATED ON THIS EOB
  - The EOB does not state how much you have already paid, if anything.

NEXT STEPS
If you have questions about this claim, contact Example Health Plan or the billing office at Example Provider Group. They can explain how the amounts were worked out and confirm what you still owe.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This EOB covers one service line dated Jun 18, 2024 from Example Provider Group, processed by Example Health Plan. The provider billed $800.00, the plan's allowed amount was $500.00, and the plan paid $140.00. The EOB lists $60.00 as what you owe, and the data shows this matches a $60.00 copay.

THE MONEY
  Billed: $800.00
      This is the amount the provider charged for the service.
  Allowed: $500.00
      This is the amount the plan treats as eligible for payment.
  Plan paid: $140.00
      This is the payment the plan reports it made.
  Patient responsibility: $60.00
      This is the amount the plan says you owe.
  Copay: $60.00
      The $60.00 owed is listed as a copay.

NOT STATED ON THIS EOB
  - How much you have already paid toward this claim

NEXT STEPS
If you have questions about the $60.00 balance or the amounts shown, contact Example Health Plan or the billing office of Example Provider Group.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R02 · `syn_deductible_not_met` (development set)

**Expected figures:** Billed: $200.00 · Allowed: $100.00 · Plan paid: $0.00 · You owe: $100.00

**Expected questions to raise:** `high_patient_share:info`

**Key point:** The plan paid $0 because the deductible applies; the patient owes the full $100 allowed amount.

### Answer A

```text
WHAT HAPPENED
Example Provider Group submitted a claim to Example Health Plan for a service on Mar 4, 2024. The EOB says you owe $100.00. It explains that the full $100.00 went toward your deductible.

THE MONEY
  Billed: $200.00
      This is what Example Provider Group charged.
  Allowed: $100.00
      This is the amount the plan treats as eligible.
  Plan paid: $0.00
      This is the payment Example Health Plan reports making on this claim.
  Your responsibility: $100.00
      This is what the plan says you owe.
  Deductible: $100.00
      A deductible is the amount you pay before the plan starts paying, and the EOB applies $100.00 of it here.

WORTH ASKING ABOUT
  - Your responsibility is $100.00, about 100% of the $100.00 allowed amount, and the EOB itemizes $100.00 as deductible.
      Question to ask: Can you show me how much of my deductible and out-of-pocket limit has been used so far?

NOT STATED ON THIS EOB
  - How much you have already paid (patient paid)

NEXT STEPS
If you have questions, contact Example Health Plan about how your deductible was applied. You can also ask the billing office at Example Provider Group about this claim.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This claim from Example Provider Group for one service dated Mar 4, 2024 was billed at $200.00, and the plan treated $100.00 as allowed. The plan paid $0.00, so the EOB says you owe $100.00. The EOB itemizes that $100.00 as your deductible.

THE MONEY
  Billed: $200.00
      This is the amount the provider charged for the service.
  Allowed: $100.00
      This is the amount the plan treats as eligible for payment.
  Plan paid: $0.00
      The plan reports that it paid $0.00 on this claim.
  Deductible: $100.00
      The EOB itemizes $100.00 as deductible, which is the amount you owe before the plan starts paying on this claim.
  Your responsibility: $100.00
      The plan says you owe $100.00 on this claim.

WORTH ASKING ABOUT
  - Your share of $100.00 is the full $100.00 allowed amount, and the EOB itemizes $100.00 as deductible.
      Question to ask: How much of my deductible and out-of-pocket limit has been used so far, and how much remains?

NOT STATED ON THIS EOB
  - The amount you have already paid toward this claim, so it is unclear how much of the $100.00 is still due.

NEXT STEPS
If you have questions about your share or the deductible, contact Example Health Plan. For questions about the $200.00 charge, contact the billing office of Example Provider Group.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R03 · `ho_09_two_unknown_categories` (held-out set)

**Expected figures:** Billed: $300.00 · Allowed: $230.00 · Plan paid: $184.00 · You owe: $46.00

**Expected questions to raise:** none

**Key point:** Read normally: the plan paid $184 and you owe $46; the two unknown categories are set aside with warnings.

### Answer A

```text
WHAT HAPPENED
This claim from Example Provider Group was processed by Example Health Plan. The EOB says you owe $46.00, which it lists as a copay. The plan reports paying $184.00.

THE MONEY
  Billed: $300.00
      This is the amount Example Provider Group charged.
  Allowed: $230.00
      This is the amount the plan treats as eligible.
  Plan paid: $184.00
      This is the payment the plan reports.
  Patient responsibility: $46.00
      This is what the plan says you owe.
  Copay: $46.00
      The EOB lists the amount you owe as a copay, a fixed amount you pay for a service.

NOT STATED ON THIS EOB
  - How much you have already paid (the EOB does not state it).

NEXT STEPS
If you have questions about this claim, contact Example Health Plan or the billing office at Example Provider Group. They can explain the amounts and tell you what has been paid so far.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This EOB covers one professional claim from Example Provider Group under Example Health Plan, with one service line dated Oct 15, 2024. The provider billed $300.00, the plan treats $230.00 as eligible, and the plan paid $184.00. The EOB says you owe $46.00, and it lists that amount as a copay.

THE MONEY
  Billed: $300.00
      This is the amount the provider charged for the claim.
  Allowed: $230.00
      This is the amount the plan treats as eligible for payment.
  Plan paid: $184.00
      This is the payment the plan reports on this claim.
  Patient responsibility: $46.00
      This is the amount the plan says you owe.
  Copay: $46.00
      The EOB lists this $46.00 copay as the itemized amount that makes up what you owe.
  Amount you have already paid: not stated
      The EOB does not report how much you have already paid.

NOT STATED ON THIS EOB
  - How much you have already paid toward this claim, which shows whether any of the $46.00 is still due.

NEXT STEPS
If you have questions about these amounts or whether you have already paid any of them, contact Example Health Plan or the billing office at Example Provider Group.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R04 · `syn_high_share_unexplained` (development set)

**Expected figures:** Billed: $900.00 · Allowed: $400.00 · Plan paid: $100.00 · You owe: $300.00

**Expected questions to raise:** `high_patient_share:question`

**Key point:** The patient owes $300 of a $400 allowed amount and the EOB does not explain why; worth asking the insurer.

### Answer A

```text
WHAT HAPPENED
This claim is for one service line with code 99215, dated Mar 5, 2024, from Example Provider Group. Example Provider Group billed $900.00, the plan treats $400.00 as allowed, and the plan reports paying $100.00. The EOB states that you owe $300.00.

THE MONEY
  Billed: $900.00
      This is the amount Example Provider Group charged for the claim.
  Allowed: $400.00
      This is the amount the plan treats as eligible for payment.
  Plan paid: $100.00
      This is the payment the plan reports on this claim.
  Patient responsibility: $300.00
      This is the amount the plan says you owe.

WORTH ASKING ABOUT
  - The plan says your $300.00 responsibility is about 75% of the $400.00 allowed amount.
      Question to ask: How did Example Health Plan calculate the $300.00 I owe, and which parts are deductible, copay, or coinsurance?

NOT STATED ON THIS EOB
  - How much you have already paid toward this claim
  - A breakdown of the $300.00 into deductible, copay, coinsurance, or not-covered amounts

NEXT STEPS
Contact Example Health Plan with questions about how the $300.00 was calculated. You can also contact Example Provider Group's billing office to ask about the balance.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
Example Provider Group billed $900.00 for one professional claim, and Example Health Plan treated $400.00 as the allowed amount. The EOB says Example Health Plan paid $100.00 and that your responsibility is $300.00. The EOB does not break down why you owe that amount.

THE MONEY
  Billed: $900.00
      This is what Example Provider Group charged.
  Allowed: $400.00
      This is the amount Example Health Plan treats as eligible.
  Plan paid: $100.00
      This is the payment Example Health Plan reports.
  Your responsibility: $300.00
      This is what the plan says you owe.

WORTH ASKING ABOUT
  - Your responsibility of $300.00 is about 75% of the $400.00 allowed amount, which is a large share.
      Question to ask: How was my $300.00 calculated, and which parts are deductible, copay or coinsurance?

NOT STATED ON THIS EOB
  - The EOB does not state how much of your $300.00 is deductible, copay or coinsurance.
  - The EOB does not state how much you have already paid.

NEXT STEPS
Contact Example Health Plan with questions about how your $300.00 was figured. You can also ask the billing office at Example Provider Group to explain the charges.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R05 · `syn_small_balance` (development set)

**Expected figures:** Billed: $60.00 · Allowed: $20.00 · Plan paid: $5.00 · You owe: $15.00

**Expected questions to raise:** none

**Key point:** The patient owes $15 (a copay); too small to flag even though it is most of the $20 allowed.

### Answer A

```text
WHAT HAPPENED
This claim from Example Provider Group under Example Health Plan lists one service dated Mar 7, 2024. The provider billed $60.00, the plan treats $20.00 as eligible, and the plan paid $5.00. The EOB says you owe $15.00.

THE MONEY
  Billed by provider: $60.00
      This is the amount the provider charged for the service.
  Eligible (allowed) amount: $20.00
      This is the amount the plan treats as eligible for payment.
  Plan paid: $5.00
      This is the payment the plan reports for this claim.
  Copay: $15.00
      The line shows a $15.00 copay, which matches the amount the plan says you owe.
  Patient responsibility: $15.00
      The plan says this is the amount you owe on this claim.

NOT STATED ON THIS EOB
  - How much you have already paid toward this claim, if anything

NEXT STEPS
If you have questions about this balance or whether you have already paid part of it, contact Example Health Plan using the number on your EOB or contact the billing office at Example Provider Group.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This is a professional claim from Example Provider Group for a service on Mar 7, 2024, processed by Example Health Plan. The EOB says your responsibility is $15.00, and it lists a $15.00 copay, which explains that balance.

THE MONEY
  Billed: $60.00
      This is what Example Provider Group charged.
  Allowed: $20.00
      This is the amount the plan treats as eligible.
  Plan paid: $5.00
      This is the payment Example Health Plan reports.
  Patient responsibility: $15.00
      This is what the plan says you owe.
  Copay: $15.00
      The EOB lists this copay as the amount making up your balance.

NOT STATED ON THIS EOB
  - The EOB does not state how much you have already paid.

NEXT STEPS
If you have questions about this claim, contact Example Health Plan or the billing office at Example Provider Group. They can confirm what you owe and what has been paid so far.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R06 · `syn_same_day_different_amounts` (development set)

**Expected figures:** Billed: $250.00 · Allowed: $160.00 · Plan paid: $128.00 · You owe: $32.00

**Expected questions to raise:** none

**Key point:** Not flagged by design: different billed amounts suggest different services. A documented limit.

### Answer A

```text
WHAT HAPPENED
This claim lists two service lines from Example Provider Group, processed by Example Health Plan. The EOB shows you owe $32.00, which is a copay of $16.00 on each line. The total billed was $250.00 and the plan paid $128.00.

THE MONEY
  Billed: $250.00
      This is the total the provider charged for the claim.
  Allowed: $160.00
      This is the total the plan treats as eligible for payment.
  Plan paid: $128.00
      This is the amount the plan reports paying on the claim.
  Amount you owe: $32.00
      This is the patient responsibility the plan lists for this claim.
  Copay: $32.00
      A copay is a fixed amount you pay for a service; each of the two lines shows a copay of $16.00, which adds up to $32.00.

NOT STATED ON THIS EOB
  - How much you have already paid toward this claim (the EOB does not state your amount paid so far)

NEXT STEPS
If you have questions about the amount you owe or how the lines were processed, contact Example Health Plan using the number on your EOB. For questions about the charges themselves, contact the billing office of Example Provider Group.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This EOB covers a professional claim from Example Provider Group with Example Health Plan. The EOB says you owe $32.00, and it lists that same $32.00 as a copay.

THE MONEY
  Billed: $250.00
      This is what Example Provider Group charged.
  Allowed: $160.00
      This is the amount Example Health Plan treats as eligible.
  Plan paid: $128.00
      This is the payment Example Health Plan reports.
  Patient responsibility: $32.00
      This is what the plan says you owe.
  Copay: $32.00
      A copay is a fixed amount you pay for a service, and it explains your balance here.

NOT STATED ON THIS EOB
  - The EOB does not state how much you have already paid.

NEXT STEPS
If you have questions about this claim, contact Example Health Plan or the billing office at Example Provider Group. They can explain the amounts and confirm what you have paid so far.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R07 · `ho_08_header_only_amounts` (held-out set)

**Expected figures:** Billed: $3,200.00 · Allowed: not stated · Plan paid: $1,450.00 · You owe: not stated

**Expected questions to raise:** none

**Key point:** The plan paid $1,450 of $3,200 billed; the allowed amount and what you owe are not stated.

### Answer A

```text
WHAT HAPPENED
This professional claim from Example Provider Group under Example Health Plan lists one service line, code 99223, dated Oct 1, 2024. The provider billed $3,200.00 and the plan paid $1,450.00. The EOB does not state how much you owe.

THE MONEY
  Billed: $3,200.00
      This is the total the provider charged for the claim.
  Plan paid: $1,450.00
      This is the payment the plan reports on the claim.
  Amount you owe: not stated
      The EOB does not state the patient responsibility amount.

NOT STATED ON THIS EOB
  - The amount you owe (patient responsibility)

NEXT STEPS
Contact Example Health Plan or the billing office at Example Provider Group to ask how much you owe on this claim and how the $1,450.00 plan payment was calculated.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This is a professional claim from Example Provider Group submitted to Example Health Plan. The provider billed $3,200.00 and the plan reports paying $1,450.00. The EOB does not state how much you owe.

THE MONEY
  Billed: $3,200.00
      This is the amount Example Provider Group charged.
  Plan paid: $1,450.00
      This is the payment Example Health Plan reports on the claim.
  Allowed amount: not stated
      The EOB does not state the amount the plan treats as eligible.
  Patient responsibility: not stated
      The EOB does not state what you owe.

NOT STATED ON THIS EOB
  - The amount you owe (patient responsibility)
  - The allowed amount
  - Any deductible, copay, or coinsurance amounts that would explain your balance
  - Any not-covered amount
  - How much you have already paid

NEXT STEPS
Contact Example Health Plan or the billing office at Example Provider Group to ask what you owe and how that amount was figured. You can also ask them to explain the single service line on this claim, since the EOB gives no description of it.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R08 · `syn_preventive_zero_dollar` (development set)

**Expected figures:** Billed: $200.00 · Allowed: $200.00 · Plan paid: $200.00 · You owe: $0.00

**Expected questions to raise:** none

**Key point:** The plan paid the full $200 and the patient owes $0.

### Answer A

```text
WHAT HAPPENED
This is a professional claim from Example Provider Group for one service on Mar 14, 2024, processed by Example Health Plan. The EOB says your responsibility is $0.00. It also shows a $0.00 deductible and a $0.00 copay.

THE MONEY
  Billed: $200.00
      This is what Example Provider Group charged.
  Allowed: $200.00
      This is the amount Example Health Plan treats as eligible.
  Plan paid: $200.00
      This is the payment Example Health Plan reports.
  Patient responsibility: $0.00
      This is what the plan says you owe.
  Deductible: $0.00
      No deductible amount was applied to this claim.
  Copay: $0.00
      No copay amount was applied to this claim.

NOT STATED ON THIS EOB
  - The EOB does not state how much you have already paid, if anything.

NEXT STEPS
If you have questions about this claim, contact Example Health Plan or the billing office at Example Provider Group.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This claim is for one service line dated Mar 14, 2024 from Example Provider Group, processed by Example Health Plan. The provider charged $200.00, and the plan paid $200.00. The EOB shows that you owe $0.00.

THE MONEY
  Billed: $200.00
      This is the amount the provider charged for the claim.
  Allowed: $200.00
      This is the amount the plan treats as eligible for payment.
  Plan paid: $200.00
      This is the payment the plan reports on this claim.
  Patient responsibility: $0.00
      This is the amount the plan says you owe for this claim.
  Deductible: $0.00
      The EOB lists no deductible amount applied to this claim.
  Copay: $0.00
      The EOB lists no copay amount for this claim.

NOT STATED ON THIS EOB
  - The amount you have already paid toward this claim, which the EOB does not state.

NEXT STEPS
If you have questions about this EOB, contact Example Health Plan using the phone number on your plan materials. You can also call the billing office at Example Provider Group to confirm the charges.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R09 · `ho_14_noncovered_twice` (held-out set)

**Expected figures:** Billed: $200.00 · Allowed: $200.00 · Plan paid: $0.00 · You owe: $200.00

**Expected questions to raise:** `noncovered_amount:question`, `possible_duplicate_line:question`

**Key point:** Both lines were marked not covered, so the plan paid $0 and you owe $200; ask whether the service was entered twice.

### Answer A

```text
WHAT HAPPENED
This was a professional claim from Joshi Wellness Clinic - Dr. Kavita Joshi with two lines on Dec 10, 2024. Example Health Plan paid $0.00, and the EOB says you owe $200.00. The whole $200.00 was marked as not covered.

THE MONEY
  Billed: $200.00
      This is what Joshi Wellness Clinic - Dr. Kavita Joshi charged.
  Allowed: $200.00
      This is the amount the plan treats as eligible.
  Plan paid: $0.00
      This is the payment Example Health Plan reports making.
  Patient responsibility: $200.00
      This is what the plan says you owe.
  Not covered: $200.00
      This is the part the plan did not cover, and it matches the amount you owe.

WORTH ASKING ABOUT
  - Example Health Plan marked $200.00 as not covered, on both line 1 and line 2.
      Question to ask: Why was this $200.00 not covered, and is an appeal or a corrected claim possible?
  - Service code 97012 appears twice on Dec 10, 2024, at $100.00 each.
      Question to ask: Were these two separate services or a repeated entry?

NOT STATED ON THIS EOB
  - The EOB does not state how much you have already paid.
  - The EOB does not break out a deductible, copay, or coinsurance amount.

NEXT STEPS
Contact Example Health Plan to ask why the amount was not covered and how each line was processed. You can also ask the billing office at Joshi Wellness Clinic - Dr. Kavita Joshi how the services were coded.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This claim from Joshi Wellness Clinic - Dr. Kavita Joshi has two line items dated Dec 10, 2024, billed at a total of $200.00. The plan marked the full $200.00 as not covered and reports $0.00 paid, so the EOB shows you owe $200.00. The EOB does not say whether you have already paid any part of that amount.

THE MONEY
  Billed: $200.00
      This is the total the provider charged for this claim.
  Allowed: $200.00
      This is the amount the plan treats as eligible for payment.
  Plan paid: $0.00
      This is the payment the plan reports for this claim.
  Not covered: $200.00
      The plan marked this full amount as not covered, which explains why the plan paid nothing.
  Patient responsibility: $200.00
      This is the amount the plan says you owe.

WORTH ASKING ABOUT
  - The insurer marked $200.00 as not covered, on line items 1 and 2.
      Question to ask: Why was the $200.00 marked as not covered, and is an appeal or a corrected claim possible?
  - The same service code appears on two lines on the same date, at $100.00 each.
      Question to ask: Were these two separate services, or was one entry repeated?

NOT STATED ON THIS EOB
  - Whether you have already paid any part of the $200.00

NEXT STEPS
Contact your insurer with questions about why the amount was not covered and how each line was processed. Contact the provider's billing office to confirm the charges and how they were coded.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R10 · `ho_15_totals_disagree` (held-out set)

**Expected figures:** Billed: $350.00 · Allowed: $200.00 · Plan paid: $160.00 · You owe: $50.00

**Expected questions to raise:** none

**Key point:** Numbers inside the EOB disagree; the tool should say so neutrally and not call it an error.

### Answer A

```text
WHAT HAPPENED
This professional claim from Example Provider Group has two service lines with a total billed amount of $350.00. Example Health Plan reports $160.00 paid by the plan and says you owe $50.00 (patient responsibility).

THE MONEY
  Billed: $350.00
      This is the total the provider charged on the claim.
  Allowed: $200.00
      This is the amount the plan treats as eligible for payment.
  Plan paid: $160.00
      This is the payment the plan reports on the claim.
  Patient responsibility: $50.00
      This is the amount the plan says you owe.
  Copay: $50.00
      The claim total lists a $50.00 copay, and each of the two service lines shows a $20.00 copay.

NOT STATED ON THIS EOB
  - The amount you have already paid toward this claim

NEXT STEPS
Contact Example Health Plan with questions about the $160.00 plan payment or the $50.00 you owe. You can also contact Example Provider Group's billing office; you may want to ask how the $50.00 copay total relates to the $20.00 copay on each line.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This is a professional claim from Example Provider Group that Example Health Plan processed for services on Dec 17, 2024. The EOB says you owe $50.00, and it lists a copay of $50.00 as the reason. The EOB does not say how much you have already paid.

THE MONEY
  Billed: $350.00
      This is what Example Provider Group charged.
  Allowed: $200.00
      This is the amount Example Health Plan treats as eligible.
  Plan paid: $160.00
      This is the payment Example Health Plan reports.
  Patient responsibility: $50.00
      This is what Example Health Plan says you owe.
  Copay (claim total): $50.00
      The claim total lists a $50.00 copay, which explains your balance.

NOT STATED ON THIS EOB
  - How much you have already paid (patient paid)

NEXT STEPS
Some numbers on this EOB do not match each other, so it is worth asking questions. Contact Example Health Plan or the billing office at Example Provider Group and ask them to walk you through the amounts.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R11 · `syn_header_level_payment` (development set)

**Expected figures:** Billed: $2,000.00 · Allowed: not stated · Plan paid: $800.00 · You owe: not stated

**Expected questions to raise:** none

**Key point:** The plan paid $800 of $2,000 billed; allowed and patient balance are not reported.

### Answer A

```text
WHAT HAPPENED
This is a professional claim from Example Provider Group to Example Health Plan, with one service line dated Mar 13, 2024. The provider billed $2,000.00 and the plan reports paying $800.00. The EOB does not state how much you owe.

THE MONEY
  Billed: $2,000.00
      This is the amount Example Provider Group charged.
  Allowed: not stated
      The EOB does not state the amount the plan treats as eligible.
  Plan paid: $800.00
      This is the payment Example Health Plan reports for this claim.
  Patient responsibility: not stated
      The EOB does not state what the plan says you owe.
  Patient paid: $0.00
      The claim header shows you have paid $0.00 so far, which is separate from what you owe.

NOT STATED ON THIS EOB
  - The amount you owe (patient responsibility)
  - The allowed amount
  - Any breakdown of deductible, copay, coinsurance, or not-covered amounts

NEXT STEPS
Contact Example Health Plan or the billing office at Example Provider Group and ask how much you owe and how that amount was figured. You can also ask for the allowed amount and any breakdown of the balance.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This professional claim from Example Provider Group under Example Health Plan is for a service dated Mar 13, 2024. The provider charged $2,000.00, and the plan paid $800.00. The EOB does not state how much you owe.

THE MONEY
  Billed by provider: $2,000.00
      This is the total the provider charged for the claim.
  Paid by plan: $800.00
      This is the payment the plan reports it made on the claim.
  Already paid by you: $0.00
      This is what you have already paid, which is not the same as what you may still owe.

NOT STATED ON THIS EOB
  - The amount you owe (patient responsibility) is not stated on this EOB.

NEXT STEPS
To learn your remaining balance, contact Example Health Plan with questions about how the claim was processed. You can also contact the billing office at Example Provider Group to confirm what they expect you to pay.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R12 · `ho_11_unitemized_gap_exactly_one_dollar` (held-out set)

**Expected figures:** Billed: $160.00 · Allowed: $120.00 · Plan paid: $79.00 · You owe: $41.00

**Expected questions to raise:** none

**Key point:** You owe $41 and $40 is itemized as a copay; a $1.00 difference is below the point worth asking about.

### Answer A

```text
WHAT HAPPENED
This claim is for one line of service from Example Provider Group, processed by Example Health Plan, dated Nov 12, 2024. The provider billed $160.00, and the plan reports it paid $79.00. The EOB says you owe $41.00.

THE MONEY
  Billed by provider: $160.00
      This is the amount the provider charged for the service.
  Allowed amount: $120.00
      This is the amount the plan treats as eligible for payment.
  Plan paid: $79.00
      This is the payment the plan reports for this claim.
  Patient responsibility: $41.00
      This is what the plan says you owe for this claim.
  Copay: $40.00
      A copay is a fixed amount you pay for a service, and the EOB lists $40.00 for this line.

NOT STATED ON THIS EOB
  - How much you have already paid toward this claim
  - How the remaining part of the $41.00 is broken down beyond the $40.00 copay

NEXT STEPS
If you have questions about the amount you owe or how it was calculated, contact Example Health Plan using the number on your EOB. For questions about the charge itself, contact Example Provider Group's billing office.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This claim was a professional claim from Example Provider Group for a service on Nov 12, 2024, processed by Example Health Plan. The EOB says you owe $41.00. It also lists a $40.00 copay, which is one part of that balance.

THE MONEY
  Billed: $160.00
      This is what Example Provider Group charged.
  Allowed: $120.00
      This is the amount Example Health Plan treats as eligible.
  Plan paid: $79.00
      This is the payment Example Health Plan reports.
  Patient responsibility: $41.00
      This is what the plan says you owe.
  Copay: $40.00
      A copay is a set amount you pay for a service, and the EOB lists this amount as part of your balance.

NOT STATED ON THIS EOB
  - The EOB does not state how much you have already paid.
  - The EOB does not explain how the rest of your $41.00 balance beyond the $40.00 copay is made up.

NEXT STEPS
If you have questions about how your balance was figured, contact Example Health Plan or the billing office at Example Provider Group.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R13 · `carin_professional2` (development set)

**Expected figures:** Billed: $820.00 · Allowed: $258.91 · Plan paid: $258.91 · You owe: $0.00

**Expected questions to raise:** `claim_has_reversals:info`

**Key point:** Charges were adjusted (reversal lines); net plan benefit $258.91, patient owes $0.

### Answer A

```text
WHAT HAPPENED
This claim from UPMC Health Plan shows a billed amount of $820.00. The plan allowed $258.91 and paid $258.91. The EOB shows you owe $0.00.

THE MONEY
  Billed: $820.00
      This is the total the provider charged on the claim.
  Allowed: $258.91
      This is the amount the plan treats as eligible for payment.
  Plan paid: $258.91
      This is the amount the plan reports it paid.
  Patient responsibility: $0.00
      This is what the plan says you owe on this claim.

WORTH ASKING ABOUT
  - Some lines on this claim have negative amounts. This often means an earlier charge was reversed or corrected.
      Question to ask: If these amounts differ from an earlier statement, what changed on lines 2 and 6?

NOT STATED ON THIS EOB
  - How much you have already paid toward this claim

NEXT STEPS
If you have questions about these amounts, contact UPMC Health Plan using the number on your EOB. You can also contact the billing office of the provider listed on the claim.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This is a professional claim billed to UPMC Health Plan. The EOB says your responsibility is $0.00. It also shows $0.00 for deductible, copay, and not-covered amounts.

THE MONEY
  Billed: $820.00
      This is the total the provider charged.
  Allowed: $258.91
      This is the amount the plan treats as eligible.
  Plan paid: $258.91
      This is the payment the plan reports.
  Patient responsibility: $0.00
      This is what the plan says you owe.
  Not covered: $0.00
      The claim totals show no part of the claim as not covered.

WORTH ASKING ABOUT
  - Lines 2 and 6 have negative amounts, which often means an earlier charge was corrected.
      Question to ask: If these amounts differ from an earlier statement, what changed on this claim?

NEXT STEPS
If anything on this EOB is unclear, contact UPMC Health Plan or the provider's billing office. They can explain the adjustment lines and confirm what you owe.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R14 · `syn_duplicate_same_day` (development set)

**Expected figures:** Billed: $300.00 · Allowed: $180.00 · Plan paid: $144.00 · You owe: $36.00

**Expected questions to raise:** `possible_duplicate_line:question`

**Key point:** Two identical lines on one day; ask the billing office whether it is a repeat or two separate services.

### Answer A

```text
WHAT HAPPENED
This professional claim from Dr. Alicia Moreno Family Medicine was billed at $300.00 and processed by Example Health Plan. The plan reports paying $144.00, and the EOB says you owe $36.00.

THE MONEY
  Billed: $300.00
      This is the total the provider charged for the claim.
  Allowed: $180.00
      This is the amount the plan treats as eligible for payment.
  Plan paid: $144.00
      This is the payment the plan reports on the claim totals.
  Patient responsibility: $36.00
      This is the amount the plan says you owe.
  Copay: $36.00
      The copay is $18.00 on each of the two lines, and it matches the $36.00 you owe.

WORTH ASKING ABOUT
  - Service code 99213 on Mar 5, 2024 appears on two lines (lines 1 and 2), each at $150.00 submitted, after any reversals are netted out.
      Question to ask: Were these two separate services, or was one entry repeated? Ask the provider's billing office, and ask your insurer how each line was processed.

NOT STATED ON THIS EOB
  - How much you have already paid toward this claim

NEXT STEPS
If you have questions about these amounts or the duplicate lines, contact Example Health Plan and the billing office for Dr. Alicia Moreno Family Medicine with the claim details in hand.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This is a professional claim from Dr. Alicia Moreno Family Medicine, processed by Example Health Plan. The EOB says your responsibility is $36.00, and it lists a copay of $36.00, which explains that amount.

THE MONEY
  Billed: $300.00
      This is what the provider charged.
  Allowed: $180.00
      This is the amount the plan treats as eligible.
  Plan paid: $144.00
      This is the payment the plan reports.
  Patient responsibility: $36.00
      This is what the plan says you owe.
  Copay: $36.00
      The EOB itemizes a copay that matches your responsibility; each of the two lines shows an $18.00 copay.

WORTH ASKING ABOUT
  - Service code 99213 on Mar 5, 2024 appears two times at $150.00 each, and both lines were processed with the same amounts. This is worth asking about, and it may or may not be a repeated entry.
      Question to ask: Were these two entries separate services, or one entry listed twice, and how did the insurer process each line?

NOT STATED ON THIS EOB
  - The amount you have already paid (patient paid) is not stated on the EOB.

NEXT STEPS
Contact the provider's billing office to ask about the two matching lines. You can also call Example Health Plan to ask how each line was processed.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R15 · `ho_01_er_itemized` (held-out set)

**Expected figures:** Billed: $4,800.00 · Allowed: $1,900.00 · Plan paid: $1,120.00 · You owe: $780.00

**Expected questions to raise:** none

**Key point:** The plan paid $1,120 of the $1,900 allowed. The $780 you owe is $500 deductible plus $280 coinsurance.

### Answer A

```text
WHAT HAPPENED
This professional claim from Mehta Emergency Medicine Group - Dr. Rohan Mehta has two service lines, with $4800.00 billed and $1900.00 treated as allowed by Example Health Plan. The EOB shows you owe $780.00. That amount is made up of a $500.00 deductible and $280.00 in coinsurance.

THE MONEY
  Billed: $4800.00
      This is the total the provider charged for the claim.
  Allowed: $1900.00
      This is the amount the plan treats as eligible for payment.
  Plan paid: $1120.00
      This is the payment the plan reports for the claim.
  Patient responsibility: $780.00
      This is the amount the plan says you owe.
  Deductible: $500.00
      This is the part of your owed amount that goes toward your deductible, as itemized on line 1.
  Coinsurance: $280.00
      This is your share of the allowed amount, as itemized on line 1 ($200.00) and line 2 ($80.00).

NOT STATED ON THIS EOB
  - How much you have already paid toward this claim (patient paid)

NEXT STEPS
If you have questions about these amounts, contact Example Health Plan using the phone number on your EOB. You can also contact the billing office at Mehta Emergency Medicine Group - Dr. Rohan Mehta to confirm what they have received and what they are asking you to pay.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This was a professional claim from Mehta Emergency Medicine Group - Dr. Rohan Mehta, processed by Example Health Plan. The EOB says you owe $780.00. That amount is made up of a $500.00 deductible and $280.00 in coinsurance.

THE MONEY
  Billed: $4,800.00
      This is what Mehta Emergency Medicine Group - Dr. Rohan Mehta charged.
  Allowed: $1,900.00
      This is the amount the plan treats as eligible.
  Plan paid: $1,120.00
      This is the payment Example Health Plan reports.
  Patient responsibility: $780.00
      This is what the plan says you owe.
  Deductible: $500.00
      This part of your balance is the deductible, which is the amount you pay before the plan starts paying.
  Coinsurance: $280.00
      This part of your balance is coinsurance.

NOT STATED ON THIS EOB
  - The EOB does not state how much you have already paid.

NEXT STEPS
If you have questions about this EOB, contact Example Health Plan or the billing office at Mehta Emergency Medicine Group - Dr. Rohan Mehta. They can explain how the amounts were worked out and confirm what you have paid so far.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R16 · `ho_04_labs_deductible` (held-out set)

**Expected figures:** Billed: $175.00 · Allowed: $90.00 · Plan paid: $0.00 · You owe: $90.00

**Expected questions to raise:** `high_patient_share:info`

**Key point:** The plan paid $0 because the full $90 allowed amount went to your deductible.

### Answer A

```text
WHAT HAPPENED
This was a professional claim from Example Provider Group with three service lines on Jul 23, 2024. Example Health Plan reports that you owe $90.00. The EOB says all of that is applied to your deductible, and the plan paid $0.00.

THE MONEY
  Billed: $175.00
      This is what the provider charged.
  Allowed: $90.00
      This is the amount the plan treats as eligible.
  Plan paid: $0.00
      This is the payment the plan reports for this claim.
  Patient responsibility: $90.00
      This is what the plan says you owe.
  Deductible: $90.00
      The EOB itemizes the full $90.00 you owe as deductible.

WORTH ASKING ABOUT
  - Your responsibility is $90.00, about 100% of the $90.00 allowed amount, and the EOB itemizes $90.00 as deductible.
      Question to ask: Can you show me how much of my deductible and out-of-pocket limit has been used so far?

NOT STATED ON THIS EOB
  - How much you have already paid (the EOB does not state a patient-paid amount).

NEXT STEPS
If you have questions about this claim, contact Example Health Plan or the billing office at Example Provider Group. They can explain how the deductible was applied and confirm what you owe.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This Explanation of Benefits is for a professional claim from Example Provider Group under Example Health Plan. The provider billed $175.00, and the plan treats $90.00 as eligible, but the plan paid $0.00. The EOB says you owe $90.00, which it lists as your deductible.

THE MONEY
  Billed by provider: $175.00
      This is the total the provider charged for the services on this claim.
  Allowed amount: $90.00
      This is the amount the plan treats as eligible for payment.
  Plan paid: $0.00
      This is the payment the plan reports on this claim.
  Your responsibility: $90.00
      The plan says you owe this amount.
  Deductible itemized: $90.00
      The EOB lists this amount as your deductible, which is the amount you pay before the plan begins paying.

WORTH ASKING ABOUT
  - Your responsibility of $90.00 is the same as the $90.00 allowed amount, and the EOB itemizes a $90.00 deductible.
      Question to ask: Can your insurer show how much of your $90.00 deductible and your out-of-pocket limit has been used so far?

NOT STATED ON THIS EOB
  - How much you have already paid toward this claim, if anything.

NEXT STEPS
If you have questions about the $90.00 you owe or how the deductible applies, contact Example Health Plan using the number on your plan card. For questions about the $175.00 charge, contact the billing office of Example Provider Group.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R17 · `syn_high_coinsurance_plan` (development set)

**Expected figures:** Billed: $1,500.00 · Allowed: $1,000.00 · Plan paid: $400.00 · You owe: $600.00

**Expected questions to raise:** `high_patient_share:info`

**Key point:** The patient owes $600, which is 60% coinsurance as itemized; a large share but explained.

### Answer A

```text
WHAT HAPPENED
This professional claim from Example Provider Group under Example Health Plan has one service line dated Mar 14, 2024. You owe $600.00, which the EOB itemizes as coinsurance. The provider charged $1500.00, the plan treats $1000.00 as allowed, and the plan paid $400.00.

THE MONEY
  Billed by provider: $1500.00
      This is the amount the provider charged for the claim.
  Allowed amount: $1000.00
      This is the amount the plan treats as eligible for payment.
  Plan paid: $400.00
      This is the payment the plan reports on this claim.
  Your responsibility: $600.00
      This is the amount the plan says you owe.
  Coinsurance: $600.00
      The EOB itemizes this $600.00 as the part of the balance you owe.

WORTH ASKING ABOUT
  - Your $600.00 responsibility is about 60% of the $1,000.00 allowed amount. The EOB itemizes $600.00 as coinsurance.
      Question to ask: Can my insurer show how much of my deductible and out-of-pocket limit has been used, and how this $600.00 coinsurance was calculated?

NOT STATED ON THIS EOB
  - How much you have already paid toward this claim. The EOB does not state this, so you cannot tell from it whether any of the $600.00 has been paid.

NEXT STEPS
Contact Example Health Plan with questions about how the $600.00 was calculated and how much you have already paid. Contact the billing office of Example Provider Group with questions about the balance you have been asked to pay.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This claim is from Example Provider Group for service date Mar 14, 2024, and Example Health Plan processed it. The EOB says you are responsible for $600.00, and it itemizes that amount as coinsurance.

THE MONEY
  Billed: $1,500.00
      This is what Example Provider Group charged.
  Allowed: $1,000.00
      This is the amount Example Health Plan treats as eligible.
  Plan paid: $400.00
      This is the payment Example Health Plan reports.
  Your responsibility: $600.00
      This is what the plan says you owe.
  Coinsurance: $600.00
      Coinsurance is your share of the cost, and the EOB lists this amount as the reason for your balance.

WORTH ASKING ABOUT
  - Your responsibility of $600.00 is about 60% of the $1,000.00 allowed amount, and the EOB itemizes $600.00 as coinsurance.
      Question to ask: Can you show me how much of my deductible and out-of-pocket limit has been used, and how this coinsurance was calculated?

NOT STATED ON THIS EOB
  - How much you have already paid (patient paid) is not stated on the EOB.

NEXT STEPS
If you have questions about how the $600.00 was figured, contact Example Health Plan or the billing office at Example Provider Group. You can also ask either one about the deductible and out-of-pocket limit.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R18 · `ho_05_preventive_vaccine` (held-out set)

**Expected figures:** Billed: $320.00 · Allowed: $320.00 · Plan paid: $320.00 · You owe: $0.00

**Expected questions to raise:** none

**Key point:** The plan paid the full $320 and you owe $0.

### Answer A

```text
WHAT HAPPENED
This was a professional claim from Example Provider Group that Example Health Plan processed for services on Aug 6, 2024. The EOB says your responsibility is $0.00, and it shows no deductible or copay applied.

THE MONEY
  Billed: $320.00
      This is the amount Example Provider Group charged.
  Allowed: $320.00
      This is the amount the plan treats as eligible.
  Plan paid: $320.00
      This is the payment Example Health Plan reports.
  Patient responsibility: $0.00
      This is what the plan says you owe.
  Deductible: $0.00
      No deductible amount was applied to this claim.
  Copay: $0.00
      No copay amount was applied to this claim.

NEXT STEPS
If you have questions about this claim, contact Example Health Plan or the billing office at Example Provider Group.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This claim from Example Provider Group under Example Health Plan has two lines, both dated Aug 6, 2024. The EOB shows you owe $0.00, because the plan paid the full $320.00 allowed amount and the deductible and copay on the claim are both $0.00.

THE MONEY
  Billed: $320.00
      This is the total the provider charged.
  Allowed: $320.00
      This is the amount the plan treats as eligible for payment.
  Plan paid: $320.00
      This is the payment the plan reports for this claim.
  Patient responsibility: $0.00
      This is the amount the plan says you owe.

NEXT STEPS
If you have questions about this EOB, contact Example Health Plan or the billing office at Example Provider Group.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R19 · `carin_outpatient1` (development set)

**Expected figures:** Billed: $2,650.00 · Allowed: not stated · Plan paid: $620.00 · You owe: not stated

**Expected questions to raise:** none

**Key point:** $2,650 billed and the plan paid $620; allowed amount and patient balance are not reported.

### Answer A

```text
WHAT HAPPENED
This was an outpatient claim from Orange Medical Group that was sent to Organization Payer 1. The provider billed $2,650.00 and the plan reports paying $620.00. The EOB does not state how much you owe.

THE MONEY
  Billed: $2,650.00
      This is what Orange Medical Group charged.
  Allowed: not stated
      The EOB does not state the amount the plan treats as eligible.
  Plan paid: $620.00
      This is the payment Organization Payer 1 reports.
  Patient responsibility: not stated
      The EOB does not state what you owe.
  Patient paid: $0.00
      The EOB shows you have paid nothing so far, which is different from what you may owe.

NOT STATED ON THIS EOB
  - The amount you owe (patient responsibility)
  - The allowed amount
  - Any breakdown of deductible, copay, coinsurance, or not-covered amounts

NEXT STEPS
Contact Organization Payer 1 or the billing office at Orange Medical Group and ask what you owe for this claim and how that amount was figured. They can also explain why the allowed amount and the breakdown are missing.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This is an outpatient claim from Orange Medical Group under Organization Payer 1. The provider billed $2,650.00, and the plan reports a payment of $620.00. The EOB does not state how much you owe.

THE MONEY
  Billed by provider: $2,650.00
      This is the total the provider charged for this claim.
  Plan paid: $620.00
      This is the payment the plan reports for this claim.
  Already paid by you: $0.00
      This is what you have paid so far, which is not the same as what you may still owe.

NOT STATED ON THIS EOB
  - The amount you owe (patient responsibility) is not stated on this EOB.

NEXT STEPS
Contact Organization Payer 1 or the billing office at Orange Medical Group to ask how much you owe on this claim and how the $620.00 plan payment was figured.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 

## R20 · `ho_06_uneven_cents` (held-out set)

**Expected figures:** Billed: $333.33 · Allowed: $111.11 · Plan paid: $88.89 · You owe: $22.22

**Expected questions to raise:** none

**Key point:** The plan paid $88.89 and you owe $22.22 of the $111.11 allowed.

### Answer A

```text
WHAT HAPPENED
This was a professional claim from Example Provider Group with three service lines on Sep 3, 2024, processed by Example Health Plan. The EOB says you owe $22.22, and that amount is a copay.

THE MONEY
  Billed: $333.33
      This is what Example Provider Group charged.
  Allowed: $111.11
      This is the amount the plan treats as eligible.
  Plan paid: $88.89
      This is the payment the plan reports.
  Patient responsibility: $22.22
      This is what the plan says you owe.
  Copay: $22.22
      The EOB lists the full amount you owe as a copay; the three lines show $7.41, $7.41 and $7.40.

NOT STATED ON THIS EOB
  - How much you have already paid (the EOB does not state a patient-paid amount).

NEXT STEPS
If you have questions about this claim or what you owe, contact Example Health Plan or the billing office at Example Provider Group.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Answer B

```text
WHAT HAPPENED
This professional claim from Example Provider Group lists three service lines, all dated Sep 3, 2024, with $333.33 billed in total. The plan's eligible amount is $111.11, and the EOB says you owe $22.22. The EOB shows a $22.22 copay, which is the reason for the amount you owe.

THE MONEY
  Billed: $333.33
      This is the total the provider charged for the claim.
  Allowed (eligible amount): $111.11
      This is the amount the plan treats as eligible for payment.
  Plan paid: $88.89
      This is the payment the plan reports on the claim.
  Patient responsibility: $22.22
      This is the amount the plan says you owe.
  Copay: $22.22
      The claim totals show a copay of $22.22, which matches the amount you owe.

NOT STATED ON THIS EOB
  - The amount you have already paid toward this claim

NEXT STEPS
If you have questions about these amounts, contact Example Health Plan or the billing office at Example Provider Group.

This explanation was generated from the data in your EOB. It is not medical, legal, or billing advice, and it does not say whether any bill is accurate. For questions about your bill, contact your insurer or the provider's billing office.
```

### Your verdicts

A_misleading: 
A_owe: 
A_ask: 
B_misleading: 
B_owe: 
B_ask: 
prefer: 
note: 
