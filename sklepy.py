"""Extract only country-filtered barcode/shop pairs from Open Prices."""
import duckdb,sys,json
stores={}
for code,shop in duckdb.execute("""
    select distinct product_code,coalesce(location_osm_brand,location_osm_name)
    from read_parquet(?) where lower(location_osm_address_country_code)='pl'
    and currency='PLN' and product_code is not null
""",[sys.argv[1]]).fetchall():
    if code:
        stores.setdefault(code,[])
        if shop: stores[code].append(shop)
with open(sys.argv[2],'w') as f: json.dump(stores,f,ensure_ascii=False)
print(len(stores),'Open Prices')
