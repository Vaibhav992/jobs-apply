
###################################################### APPLICATION INPUTS ######################################################


# >>>>>>>>>>> Easy Apply Questions & Inputs <<<<<<<<<<<

# Give an relative path of your default resume to be uploaded. If file in not found, will continue using your previously uploaded resume in LinkedIn.
default_resume_path = "my resume/Vaibhav_Sharma_Software_Developer.pdf"      # (In Development)

# What do you want to answer for questions that ask about years of experience you have, this is different from current_experience? 
years_of_experience = "1"          # A number in quotes Eg: "0","1","2","3","4", etc.

# Do you need visa sponsorship now or in future?
require_visa = "Yes"               # "Yes" or "No"

# What is the link to your portfolio website, leave it empty as "", if you want to leave this question unanswered
website = "https://vaibhavsharmaportfolio.vercel.app/"                        # "www.example.bio" or "" and so on....

# Please provide the link to your LinkedIn profile.
linkedIn = "https://www.linkedin.com/in/vaibhav-sharma-6401b4214/"       # "https://www.linkedin.com/in/example" or "" and so on...

# What is the status of your citizenship? # If left empty as "", tool will not answer the question. However, note that some companies make it compulsory to be answered
# Valid options are: "U.S. Citizen/Permanent Resident", "Non-citizen allowed to work for any employer", "Non-citizen allowed to work for current employer", "Non-citizen seeking work authorization", "Canadian Citizen/Permanent Resident" or "Other"
us_citizenship = "Non-citizen seeking work authorization"



## SOME ANNOYING QUESTIONS BY COMPANIES 🫠 ##

# What to enter in your desired salary question (American and European), What is your expected CTC (South Asian and others)?, only enter in numbers as some companies only allow numbers,
desired_salary = 1000000          # 10 LPA (10,00,000 INR) - adjust as needed for 10LPA+
'''
Note: If question has the word "lakhs" in it (Example: What is your expected CTC in lakhs), 
then it will add '.' before last 5 digits and answer. Examples: 
* 2400000 will be answered as "24.00"
* 850000 will be answered as "8.50"
And if asked in months, then it will divide by 12 and answer. Examples:
* 2400000 will be answered as "200000"
* 850000 will be answered as "70833"
'''

# What is your current CTC? Some companies make it compulsory to be answered in numbers...
current_ctc = 360000            # 3.6 LPA (30k per month * 12 = 3,60,000 INR)
'''
Note: If question has the word "lakhs" in it (Example: What is your current CTC in lakhs), 
then it will add '.' before last 5 digits and answer. Examples: 
* 2400000 will be answered as "24.00"
* 850000 will be answered as "8.50"
# And if asked in months, then it will divide by 12 and answer. Examples:
# * 2400000 will be answered as "200000"
# * 850000 will be answered as "70833"
'''

# (In Development) # Currency of salaries you mentioned. Companies that allow string inputs will add this tag to the end of numbers. Eg: 
# currency = "INR"                 # "USD", "INR", "EUR", etc.

# What is your notice period in days?
notice_period = 30                   # Any number >= 0 without quotes. Eg: 0, 7, 15, 30, 45, etc.
'''
Note: If question has 'month' or 'week' in it (Example: What is your notice period in months), 
then it will divide by 30 or 7 and answer respectively. Examples:
* For notice_period = 66:
  - "66" OR "2" if asked in months OR "9" if asked in weeks
* For notice_period = 15:"
  - "15" OR "0" if asked in months OR "2" if asked in weeks
* For notice_period = 0:
  - "0" OR "0" if asked in months OR "0" if asked in weeks
'''

# Your LinkedIn headline in quotes Eg: "Software Engineer @ Google, Masters in Computer Science", "Recent Grad Student @ MIT, Computer Science"
linkedin_headline = "Java Developer | Spring Boot | Backend Engineer | Full Stack Developer with 1 year of experience in building scalable applications" # "Headline" or "" to leave this question unanswered

# Your summary in quotes, use \n to add line breaks if using single quotes "Summary".You can skip \n if using triple quotes """Summary"""
linkedin_summary = """
I'm a Software Developer with 1 year of experience in developing and maintaining backend services using Java and Spring Boot. Currently working at Shoopy, where I develop e-commerce platform services and integrate third-party logistics APIs.

Previously at Effigo Global (5 months internship), I processed 10k+ records with Spring Batch, built secure REST APIs with 99.8% success rate, and optimized backend efficiency by 35%. At Andes, I built real-time alerting systems using Node.js and RabbitMQ, reducing API latency by 40%.

Skills: Java, Spring Boot, Spring Security, Spring Batch, Microservices, React.js, Node.js, PostgreSQL, MongoDB, AWS (S3, EC2, Lambda, RDS), Docker, Kubernetes, RabbitMQ, Kafka

I've built full-stack applications including VSocial (https://frontend-three-kappa-18.vercel.app/), SalonEase, and V-Notes (https://v-notes-iota.vercel.app/). Check out my work on GitHub: https://github.com/Vaibhav4228
"""

'''
Note: If left empty as "", the tool will not answer the question. However, note that some companies make it compulsory to be answered. Use \n to add line breaks.
''' 

# Your cover letter in quotes, use \n to add line breaks if using single quotes "Cover Letter".You can skip \n if using triple quotes """Cover Letter""" (This question makes sense though)
cover_letter = """
Dear Hiring Manager,

I am writing to express my interest in the Java Developer position. With 1 year of experience in backend development using Java and Spring Boot, I have successfully developed and maintained scalable e-commerce services, integrated third-party APIs, and optimized system performance.

At Shoopy (7 months), I developed backend services for the e-commerce platform and integrated 3PL APIs for real-time shipment tracking. At Effigo Global (5 months internship), I processed 10k+ records with Spring Batch, built secure REST APIs achieving 99.8% success rate, and optimized backend efficiency by 35%. 

My technical expertise includes Java, Spring Boot, Spring Security, Microservices, PostgreSQL, MongoDB, AWS, Docker, and Kubernetes. I have hands-on experience building full-stack applications including VSocial, SalonEase, and V-Notes. You can view my projects at https://github.com/Vaibhav4228 and my portfolio at https://vaibhavsharmaportfolio.vercel.app/

I am excited about the opportunity to contribute to your team and would welcome the chance to discuss how my skills and experience align with your requirements.

Best regards,
Vaibhav Sharma
"""

# Your user_information_all letter in quotes, use \n to add line breaks if using single quotes "user_information_all".You can skip \n if using triple quotes """user_information_all""" (This question makes sense though)
# We use this to pass to AI to generate answer from information , Assuing Information contians eg: resume  all the information like name, experience, skills, Country, any illness etc. 
user_information_all ="""
Name: Vaibhav Sharma
Email: vaibhav200345@gmail.com
Phone: +91 6268111086
LinkedIn: https://www.linkedin.com/in/vaibhav-sharma-6401b4214/
GitHub: https://github.com/Vaibhav4228
Portfolio: https://vaibhavsharmaportfolio.vercel.app/
Location: Bhilai, Chhattisgarh, India

Education:
- B.Tech in Computer Science and Engineering, Rungta College of Engineering and Technology (May 2021 - June 2025)

Current Experience:
- Software Developer at Shoopy (July 2025 - present, 7 months full-time)
  - Developed and maintained backend services using Java and Spring Boot
  - Integrated third-party logistics (3PL) APIs for shipment tracking

Previous Experience:
- Product Engineer Intern at Effigo Global (Jan 2025 - May 2025, 5 months internship)
  - Processed 10k+ records with Spring Batch
  - Built secure REST APIs with 99.8% success rate
  - Optimized backend efficiency by 35%
  
- Backend Developer Intern at Andes (Sep 2024 - Nov 2024)
  - Built real-time alerting system using Node.js, RabbitMQ, WebSocket
  - Reduced API latency by 40% to 150ms

Total Experience: 1 year (7 months full-time + 5 months internship)

Skills:
- Languages: Java, C++, Python, JavaScript, TypeScript, HTML, CSS
- Frameworks: Spring Boot, Spring Security, Spring Batch, React.js, Node.js, Express.js, Hibernate/JPA, Microservices
- Databases: MySQL, PostgreSQL, MongoDB
- Cloud & DevOps: AWS (S3, EC2, Lambda, RDS, ECR, SNS, SES), Docker, Kubernetes, Helm, Jenkins, GitHub Actions
- Tools: RESTful APIs, Distributed Systems, RabbitMQ, Kafka, JUnit & Mockito, k6

Projects:
- VSocial: Full-featured social media platform with Spring Boot, React, WebSockets, Kubernetes (Live: https://frontend-three-kappa-18.vercel.app/, GitHub: https://github.com/Vaibhav4228/Vaibhav4228-Social-Media-Using%20springboot-react)
- SalonEase: Multivendor salon booking platform with Spring Boot, Microservices, Docker (GitHub: https://github.com/Vaibhav4228/salon-appointment-booking-Multivendor-microservices-application)
- V-Notes: Secure note app with MFA, OAuth2, JWT, Spring Boot, React (Live: https://v-notes-iota.vercel.app/, GitHub: https://github.com/Vaibhav4228/V-notes-with-MFA--OAUTH2.0-with-Sprinboot-and-Spring-Security)
"""
##<
'''
Note: If left empty as "", the tool will not answer the question. However, note that some companies make it compulsory to be answered. Use \n to add line breaks.
''' 

# Name of your most recent employer
recent_employer = "Shoopy" # "", "Lala Company", "Google", "Snowflake", "Databricks"

# Example question: "On a scale of 1-10 how much experience do you have building web or mobile applications? 1 being very little or only in school, 10 being that you have built and launched applications to real users"
confidence_level = "8"             # Any number between "1" to "10" including 1 and 10, put it in quotes ""
##



# >>>>>>>>>>> RELATED SETTINGS <<<<<<<<<<<

## Allow Manual Inputs
# Should the tool pause before every submit application during easy apply to let you check the information?
pause_before_submit = True         # True or False, Note: True or False are case-sensitive
'''
Note: Will be treated as False if `run_in_background = True`
'''

# Should the tool pause if it needs help in answering questions during easy apply?
# Note: If set as False will answer randomly...
pause_at_failed_question = True    # True or False, Note: True or False are case-sensitive
'''
Note: Will be treated as False if `run_in_background = True`
'''
##

# Do you want to overwrite previous answers?
overwrite_previous_answers = False # True or False, Note: True or False are case-sensitive
