import requests
 
def get_cat_fact()->list:
    """
        A function for cat fact
        Returns:
            list: a list of cat fact
    """
    utl = "https://catfact.ninja/fact"
    res = requests.get(utl)
    if res.status_code != 200:
        return []
    data = res.json()
    return [data['fact']]
    print(data)
   
if __name__ == "__main__":
    get_cat_fact()