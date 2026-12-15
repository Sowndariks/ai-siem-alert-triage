from google import genai
from dotenv import load_dotenv
load_dotenv()
client = genai.Client()
with open("alerts.txt") as file:
    all_text = file.read()
    alerts = all_text.split("---")
    print(len(alerts))
    severities = []
    ranks = {"Low": 1, "Medium": 2,  "High": 3, "Critical": 4}
    results = []
    for alert in alerts:
       prompt = "Explain this security alert in simple words : explain the alert in two short sentences and give a severity of Low, Medium, High, or Critical. Reply in exactly this format, with nothing else: Summary: ... Severity: ...Source IP: ..." + "\n" + alert
       response = client.models.generate_content(model="gemini-3-flash-preview", contents=prompt)
       lines = response.text.split("\n")
      
       if len(lines) < 3:
           print("Bad reply from AI, skipping this alert")
           continue
       severity_line = lines[1]
       severity = severity_line.replace("Severity: ", "")
       print(severity)
       summary_line = lines[0]
       summary = summary_line.replace("Summary: ", "")
       print(summary)
       score = ranks[severity]
       pair = [severity, score]
       results.append([score, alert])
       severities.append(severity)
       results.sort(reverse=True)
    for score, alert in results:
        print("Priority: " ,score, alert)
   
