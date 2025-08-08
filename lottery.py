import requests
from bs4 import BeautifulSoup

# Make the search query based on the given year
def GetSearchQuery(year):

    # Create Query
    # EXAMPLE: https://www.lottomaxnumbers.com/numbers/2024
    query = "https://www.lottomaxnumbers.com/numbers/" + year

    return query
# End SearchQuery

# Get all datasets from a given year
def GetYearSet(year):
    url = GetSearchQuery(year)
    headers = {'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/102.0.0.0 Safari/537.36'}

    r = requests.get(url, headers=headers)

    # Parsing the HTML, get all the number sets
    soup = BeautifulSoup(r.content, 'html.parser')
    s = soup.find('table', {"class" : "archiveResults mobFormat"})
    content = s.find_all("ul", class_='balls')

    numSets = []

    # Parse through all numbers, and create a list of all number sets
    for i in content:
        numbers = i.find_all("li", class_='ball ball')

        tmpNumSet = []
        for num in numbers:
            tmpNumSet.append(num.get_text().strip())

        numSets.append(tmpNumSet)

    return numSets
# End GetYearSet

# Get the most common number for each position in the dataset
def GetMostCommon(numSets):
    masterNum = []
    for i in range(0, 7):
        tmpNumSet = []

        for numSet in numSets:
            tmpNumSet.append(numSet[i])
        
        masterNum.append(max(set(tmpNumSet), key=tmpNumSet.count))

    return masterNum
# End GetMostCommon

# Get an array of years that can be used to create a query for each year
def GetYears():
    url = "https://www.lottomaxnumbers.com/numbers/2025"
    headers = {'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/102.0.0.0 Safari/537.36'}

    r = requests.get(url, headers=headers)

    # Parsing the HTML, get all years
    soup = BeautifulSoup(r.content, 'html.parser')
    s = soup.find('div', {"class" : "yearList"})
    content = s.find_all("a", class_='btn')
    
    years = []

    for i in content:
        i = i.get_text().strip()
        if(i.isdigit() == True):
            years.append(i)
    
    return years
# End GetYears

def main():
    years = GetYears()
    numSets = []

    for i in years:
        numSets = numSets + GetYearSet(i)

    masterNum = GetMostCommon(numSets)

    return masterNum

# masterNum = main()
# print("+--- Lottery Predictor ---+")
# print("Based on histroical data from 2009 - present,")
# print("here are the most probable numbers for each position:")
# print(masterNum[0] + "-" + masterNum[1] + "-" + masterNum[2] + "-" + masterNum[3] + "-" + masterNum[4] + "-" + masterNum[5] + "-" + masterNum[6])
