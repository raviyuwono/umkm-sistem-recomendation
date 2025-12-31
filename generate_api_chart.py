import matplotlib.pyplot as plt
from pathlib import Path

# Data dari hasil testing
endpoints = ['predict', 'batch', 'caption', 'hashtags', 
             'posting-time', 'complete', 'health', 'model/status']
times = [8.3, 45.2, 12.1, 5.4, 3.2, 18.7, 2.1, 1.8]

# Create bar chart
plt.figure(figsize=(10, 6))
plt.bar(endpoints, times, color='steelblue')
plt.xlabel('API Endpoints')
plt.ylabel('Response Time (ms)')
plt.title('API Response Time per Endpoint')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('gambar/api-response-time.png', dpi=300)