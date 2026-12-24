import requests
base='https://services2.arcgis.com/vKb0s8tBIA3bdocZ/arcgis/rest/services/'
if __name__=='__main__':
 print([s['name'] for s in requests.get(base+'?f=json').json()['services'] if any(x in s['name'].lower() for x in ('regional_council','urban_rural','island','territorial_authority')) and ('2026' in s['name'] or 'island' in s['name'].lower())])
