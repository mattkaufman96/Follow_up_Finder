# Follow-up Finder

This is a small tool I built using Python in Creating Coding Careers’ Pre-Apprenticeship program. Its purpose is to read a file of folks I’ve contacted and tell me who is due for a follow up. The finder tells me who has gone 7 or more days without a follow up from me.

## What it does

Counts contacts in each pipeline stage (Outreach, Connected, Info Interview, Thanked, Champion). Does not account for Uncontacted contacts
Tells me who in Outreach or Connected has not been touched in 7 or more days. 
Suggests a "touch by" date that skips weekends and US public holidays, using the free Nager.Date holiday API

## How to run it

You need Python 3. Nothing else to install.

Open the repository in your GitHub Codespace
In the terminal, run: “python3 follow_up_finder.py”
It reads sample_contacts.csv, a fictional sample file I’ve included in the repository, and it prints the results
Tells you who needs follow up from the CSV
The output should look something like this: 
Status: 200
Not due yet, with a suggested touch-by date:
  TEST Cy at Example Company | Outreach | touch by Fri, Nov 20
Contacts per stage:
  Outreach 3
  Connected 1
  Thanked 1
  Champion 1
Skipped, no stage: 1
Possible duplicates to check in GHL: ['dana, Northfield Software']
Due for a follow-up (7 or more days since the last touch):
  TEST Ada at Example Company | Outreach | 12 days
  Dana at Northfield Software | Connected | 9 days
  TEST Ben at Example Company | Outreach | 8 days

## What it does not do

Does not contact anyone
Does not integrate with CRM or LinkedIn
Does not make changes to records

## Privacy

All sample contacts are fictional (made up). Real contact data never goes in this repository. The .gitignore keeps this private folder out of Git.

## What I would add next 

A way for you to privately report on your own real data. 
