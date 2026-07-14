import os
import random
import pandas as pd

ROLE_SKILLS = {
    "Data Analyst": ["python","sql","excel","power bi","tableau","pandas","numpy","statistics","data visualization","etl","dashboard","reporting","mysql","postgresql","business intelligence"],
    "Data Scientist": ["python","machine learning","deep learning","tensorflow","keras","pytorch","scikit-learn","statistics","pandas","numpy","nlp","computer vision","feature engineering","model deployment"],
    "Machine Learning Engineer": ["python","tensorflow","keras","pytorch","mlops","docker","kubernetes","aws","azure","feature engineering","model deployment","deep learning"],
    "AI Engineer": ["python","llm","generative ai","langchain","huggingface","rag","vector database","prompt engineering","transformers","nlp"],
    "Backend Developer": ["java","spring boot","python","django","flask","nodejs","express","mysql","mongodb","rest api","jwt","microservices","redis","docker"],
    "Frontend Developer": ["html","css","javascript","typescript","react","angular","vue","tailwind","bootstrap","redux","responsive design","ui","ux"],
    "Full Stack Developer": ["html","css","javascript","react","nodejs","express","mongodb","mysql","python","django","git","docker","rest api"],
    "Python Developer": ["python","django","flask","fastapi","mysql","postgresql","rest api","oop","git"],
    "Java Developer": ["java","spring","spring boot","hibernate","mysql","rest api","maven","git"],
    "React Developer": ["react","javascript","typescript","redux","html","css","tailwind","api"],
    "Node.js Developer": ["nodejs","express","mongodb","mysql","rest api","jwt","docker"],
    "Android Developer": ["java","kotlin","android studio","firebase","xml","sqlite","rest api"],
    "Flutter Developer": ["flutter","dart","firebase","rest api","state management"],
    "Cloud Engineer": ["aws","azure","gcp","docker","kubernetes","terraform","linux","networking","cloud security","iam"],
    "AWS Cloud Engineer": ["aws","ec2","s3","lambda","iam","cloudformation","vpc"],
    "Azure Cloud Engineer": ["azure","virtual machines","azure storage","azure functions","azure devops"],
    "GCP Cloud Engineer": ["gcp","bigquery","cloud run","compute engine","cloud storage"],
    "DevOps Engineer": ["docker","kubernetes","jenkins","terraform","ansible","linux","bash","github actions","ci/cd","prometheus","grafana"],
    "Site Reliability Engineer": ["linux","docker","kubernetes","monitoring","grafana","prometheus","aws"],
    "Cyber Security Analyst": ["network security","ethical hacking","penetration testing","linux","wireshark","nmap","owasp","firewall","python"],
    "Ethical Hacker": ["kali linux","burp suite","nmap","metasploit","owasp","python"],
    "SOC Analyst": ["siem","splunk","incident response","network security","linux"],
    "Database Administrator": ["mysql","postgresql","oracle","sql server","backup","query optimization","performance tuning"],
    "SQL Developer": ["sql","mysql","postgresql","stored procedures","views","joins"],
    "QA Engineer": ["manual testing","automation testing","selenium","postman","jira","python"],
    "SDET": ["selenium","java","python","automation","api testing","cypress"],
    "Network Engineer": ["networking","ccna","routing","switching","firewall","linux"],
    "Linux Administrator": ["linux","bash","shell scripting","networking","system administration"],
    "UI/UX Designer": ["figma","adobe xd","wireframing","prototyping","ui","ux"],
    "Business Analyst": ["excel","power bi","sql","requirements gathering","communication","documentation"],
    "BI Developer": ["power bi","tableau","sql","etl","data warehouse","dashboard"],
    "Data Engineer": ["python","sql","spark","hadoop","airflow","etl","aws"],
    "Big Data Engineer": ["spark","hadoop","kafka","hive","scala","python"],
    "Blockchain Developer": ["solidity","ethereum","web3","smart contracts"],
    "Game Developer": ["unity","c#","unreal engine","game physics"],
    "IoT Engineer": ["arduino","raspberry pi","mqtt","embedded c","iot"],
    "Embedded Engineer": ["embedded c","c++","microcontrollers","stm32","rtos"],
}

SOFT_SKILLS = [
    "communication","teamwork","problem solving","critical thinking",
    "leadership","adaptability","time management","analytical thinking",
    "creativity","presentation","debugging","agile"
]

TOOLS = [
    "git","github","vs code","pycharm","jupyter","google colab",
    "postman","jira","figma","linux"
]

EDUCATION = ["B.Tech","BCA","MCA","B.Sc","M.Tech"]
EXPERIENCE = ["Fresher","0-1 Years","1-3 Years","3-5 Years"]

def generate_synthetic(rows_per_role=400):
    rows=[]
    for role, skills in ROLE_SKILLS.items():
        for _ in range(rows_per_role):
            tech=random.sample(skills, random.randint(min(5,len(skills)), min(10,len(skills))))
            soft=random.sample(SOFT_SKILLS, random.randint(2,4))
            tools=random.sample(TOOLS, random.randint(1,3))
            all_skills=tech+soft+tools
            random.shuffle(all_skills)
            rows.append({
                "skills":" ".join(all_skills),
                "job_role":role,
                "experience":random.choice(EXPERIENCE),
                "education":random.choice(EDUCATION)
            })

    df=pd.DataFrame(rows).sample(frac=1, random_state=42).reset_index(drop=True)
    os.makedirs("data",exist_ok=True)
    df.to_csv("data/train_data.csv", index=False)
    return df

def build_dataset():
    path="data/train_data.csv"
    if os.path.exists(path):
        df=pd.read_csv(path)
        required={"skills","job_role","experience","education"}
        if required.issubset(df.columns) and len(df)>1000:
            return df
    return generate_synthetic()

if __name__=="__main__":
    df=build_dataset()
    print(df.head())
    print("Records:", len(df))
    print("Roles:", df["job_role"].nunique())
