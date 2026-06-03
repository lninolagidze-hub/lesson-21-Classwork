# მოცემულია მისამართი: https://jsonplaceholder.typicode.com/photos სადაც განთავსებულია 5000 ფოტოს
# ინფორმაცია json-ის სახით, თითოეულ ფოტოზე მისაკითხად, ბოლოში დაუწერეთ ფოტოს აიდი, მაგალითად:
# https://jsonplaceholder.typicode.com/photos/1
# https://jsonplaceholder.typicode.com/photos/2
# ...
# https://jsonplaceholder.typicode.com/photos/5000

# თქვენი დავალებაა დაწეროთ სკრიპტი, რომელიც სათითაოდ მიაკითხავს 5000-ივე ფოტოს პარალელურად(ThreadPoolExecutor)-ის გამოყენებით,
# გამოიყენეთ ოპტიმალური max_workers რათა მოხდეს ოპტიმალურ დროში წამოღება ყველა ფოტოს ინფორმაციის და საბოლოოდ ჩაწერეთ photos.json
# ფაილში ლამაზად ფორმატირებული JSON-ის სახით. დაბეჭდეთ მთლიანი შესრულების დრო

# აუცილებლად გამოიყენეთ:
# requests
# ThreadPoolExecutor
# json
# time

# გაითვალისწინეთ! ფაილში თითოეული ფოტოს მონაცემები ჩაწერილი უნდა იყოს სტანდარტულად,
# json სტრუქტურირებულად, თანმიმდევრულად(აიდით 1, აიდით 2, და ა.შ)

# მინიშნება: დაგჭირდებათ ფუნქცია, რომელიც ერთ არგუმენტად იღებს ფოტოს ID-ს და აბრუნებს შესაბამის JSON ინფორმაციას.


# import requests
# import json
# import time
# from concurrent.futures import ThreadPoolExecutor
def main():
    start = time.time()

    MAX_WORKERS = 30
    photos = {}

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {executor.submit(get_photo, i): i for i in range(1, 5001)}

        for future in as_completed(futures):
            result = future.result()
            if result:
                photos[result["id"]] = result

    ordered_photos = [photos[i] for i in range(1, 5001) if i in photos]

    with open("photos.json", "w", encoding="utf-8") as file:
        json.dump(ordered_photos, file, indent=4, ensure_ascii=False)

    end = time.time()

    print(f"Saved {len(ordered_photos)} photos")
    print(f"Total time: {end - start:.2f} seconds")


main()
