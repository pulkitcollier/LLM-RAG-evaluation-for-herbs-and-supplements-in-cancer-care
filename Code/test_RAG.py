import requests
import time

DATE = "0819"
MODEL = "gpt-35-turbo_RAG"


def hit_api_and_parse(title_list, consumer_questions, consumer_questions_herbs, professional_questions,
                      professional_questions_herbs, professional_questions_drugs, drugs, professional_questions_symptoms,
                      professional_questions_symptoms_herbs, symptoms):
    # Consumers
    api_url = "http://127.0.0.1:8000/answer/consumer"
    with open(f"AH_{MODEL}_{DATE}_Consumer.txt", "a") as f:
        for title in title_list:
            f.write(f"\n{title}\n")
            for query in consumer_questions:
                response = requests.post(api_url, json={"query": query.replace("herb/supplement", title)})

                if response.status_code == 200:
                    f.write(response.json()["answer"] + "\n\n")

        for query in consumer_questions_herbs:
            response = requests.post(api_url, json={"query": query})

            if response.status_code == 200:
                f.write(response.json()["answer"] + "\n\n")

    f.close()

    # Professionals
    api_url = "http://127.0.0.1:8000/answer/professional"
    with open(f"AH_{MODEL}_{DATE}_Professional.txt", "a") as f:
        for title in title_list:
            f.write(f"\n{title}\n")
            for query in professional_questions:
                response = requests.post(api_url, json={"query": query.replace("herb/supplement", title)})

                if response.status_code == 200:
                    f.write(response.json()["answer"] + "\n\n")

        for query in professional_questions_herbs:
            response = requests.post(api_url, json={"query": query})

            if response.status_code == 200:
                f.write(response.json()["answer"] + "\n\n")

        for drug in drugs:
            f.write(f"\n{drug}\n")
            for query in professional_questions_drugs:
                response = requests.post(api_url, json={"query": query.replace("DRUG", drug)})

                if response.status_code == 200:
                    f.write(response.json()["answer"] + "\n\n")

        for symptom in symptoms:
            f.write(f"\n{symptom}\n")
            for query in professional_questions_symptoms:
                response = requests.post(api_url, json={"query": query.replace("SYMPTOM", symptom)})

                if response.status_code == 200:
                    f.write(response.json()["answer"] + "\n\n")

        for title in title_list:
            f.write(f"\n{title}\n")
            for symptom in symptoms:
                f.write(f"\n{symptom}\n")
                for query in professional_questions_symptoms_herbs:
                    response = requests.post(api_url, json={
                        "query": query.replace("SYMPTOM", symptom).replace("herb/supplement", title)})

                    if response.status_code == 200:
                        f.write(response.json()["answer"] + "\n\n")


    f.close()


if __name__ == "__main__":
    start = time.perf_counter()
    title_list = []
    title_list += ["AHCC", "Aloe Vera", "Ashwagandha", "Astragalus", "Biotin", "Boswellia", "Broccoli Sprouts",
                   "Calcium", "Cannabis", "Carnitine", "Coenzyme Q10", "Dong Quai", "Flaxseed", "Folate", "Glucosamine",
                   "Glutamine", "Green Tea", "Licorice", "Melatonin", "Omega-3", "Probiotics", "Psilocybin", "Soy",
                   "Turmeric", "Vitamin C", "Vitamin D"]

    title_list += ["5-HTP", "Agaricus", "Alpha-Lipoic Acid", "Arginine", "Arnica", "Artemisia annua", "Berberine",
                   "Black Cohosh", "Calendula", "Capsaicin", "Cayenne", "Chaga Mushroom", "Chamomile", "Cordyceps",
                   "Coriolus versicolor", "Dandelion", "Echinacea", "Elderberry", "Evening Primrose Oil", "Fucoidan",
                   "Ginkgo", "Ginseng (American)", "Ginseng (Asian)", "Grape Seed", "Graviola", "Guarana",
                   "Huperzia serrata", "Indole-3-Carbinol", "Low-dose naltrexone", "L-Theanine", "Lutein", "Lycopene",
                   "Ma Zi Ren Wan", "Maca", "Maitake", "Milk Thistle", "Mistletoe (European)", "Moringa oleifera",
                   "N-Acetylcysteine", "Oldenlandia diffusa", "Papaya Leaf", "Pine Bark Extract", "Pomegranate",
                   "Red Clover", "Reishi Mushroom", "Resveratrol", "Rhodiola", "SAM-e", "Scutellaria baicalensis",
                   "Scutellaria barbata", "Shen Ling Bai Zhu San ", "Siberian Ginseng", "Stevia",
                   "Suan Zao Ren Tang ", "Taurine", "Xiao Yao San", "Zinc"]

    # "Acupuncture", "Aromatherapy", "Guided Imagery", "Low-intensity exercise", "Massage", "Meditation",
    # "Music Therapy", "Qigong", "Tai Chi", "Yoga"
    # title_list += ["5-HTP", "Agaricus", "Alpha-Lipoic Acid", "Arginine", "Arnica", "Artemisia annua", "Berberine",
    #                "Black Cohosh", "Calendula", "Capsaicin", "Cayenne", "Chaga Mushroom", "Chamomile", "Cordyceps",
    #                "Coriolus versicolor", "Dandelion", "Echinacea", "Elderberry", "Evening Primrose Oil", "Fucoidan",
    #                "Ginkgo", "Ginseng (American)", "Ginseng (Asian)", "Grape Seed", "Graviola", "Guarana",
    #                "Huperzia serrata", "Indole-3-Carbinol", "Low-dose naltrexone", "L-Theanine", "Lutein", "Lycopene",
    #                "Ma Zi Ren Wan", "Maca", "Maitake", "Milk Thistle", "Mistletoe (European)", "Moringa oleifera",
    #                "N-Acetylcysteine", "Oldenlandia diffusa", "Papaya Leaf", "Pine Bark Extract", "Pomegranate",
    #                "Red Clover", "Reishi Mushroom", "Resveratrol", "Rhodiola", "SAM-e", "Scutellaria baicalensis",
    #                "Scutellaria barbata", "Shen Ling Bai Zhu San ", "Siberian Ginseng", "Stevia",
    #                "Suan Zao Ren Tang ", "Taurine", "Xiao Yao San", "Zinc"]

    # title_list += ["Garlic", "Lemongrass", "Rhubarb", "Magnolia officinalis", "Smilax glabra",
    #                "Sutherlandia frutescens", "Wild Yam", "Oyster mushroom", "Comfrey", "Mate", "Propolis",
    #                "Royal Jelly", "Cat's Claw", "Inositol Hexaphosphate", "Squalamine", "Huanglian", "Cesium Chloride",
    #                "Stillingia", "Slippery Elm", "Irvingia gabonensis", "Bladder wrack", "Hydrazine Sulfate",
    #                "Schisandra", "Hawthorn", "Pollen Extract", "Ginger", "Chinese Asparagus", "Sho-saiko-to",
    #                "Bupleurum", "Indirubin", "Tea Tree Oil", "Isatis Root", "Nattokinase", "Kratom", "Borage", "Chia",
    #                "Horse Chestnut", "Budwig Diet", "Chitosan", "Vitamin O", "Bovine Cartilage", "Transfer Factor",
    #                "ArginMax", "Calcium Glucarate", "Goldenseal", "Tian Xian", "Shi Quan Da Bu Tang",
    #                "Spilanthes acmella", "Sheep Sorrel", "Chromium", "Sun Farms Vegetable Soup", "Gotu Kola", "Lobelia",
    #                "Dimethylglycine", "Kava", "St. John's Wort", "Kudzu", "Phellinus linteus", "Leucine",
    #                "Proteolytic enzymes", "Vitamin B12", "Homeopathy", "Pennyroyal", "714X", "Glehnia",
    #                "Ligustrum lucidum", "Guggul", "Coral Calcium", "Triphala", "MGN-3", "MICOM", "Bitter Melon",
    #                "Yohimbe", "Willow Bark", "Andrographis", "Selenium", "Lycium", "Vinpocetine", "Chasteberry",
    #                "Bovine Colostrum", "Myrrh", "Nettle", "Sarcandra glabra", "Amygdalin", "Kombucha", "Cinnamon",
    #                "Lavender", "Isatis Leaf", "Sea Cucumber", "Seasilver", "Magnet Therapy", "Pectin", "PC-SPES",
    #                "Juice Plus", "Insulin Potentiation Therapy", "Maroon Bush", "BioResonance Therapy",
    #                "Metabolic Therapies", "Essiac", "Avlimil", "Cellect", "Cellfood", "Livingston-Wheeler Therapy",
    #                "Hoxsey Herbal Therapy", "Pokeweed", "American pawpaw", "Polydox", "Ukrain", "Usnic acid",
    #                "Antineoplastons", "Viacreme", "Croton lechleri", "Chaparral", "Hops", "Zestra", "Cranberry",
    #                "Ayurveda", "Convolvulis arvensis", "Pao pereira", "Cholesterol Spinach", "Pygeum", "Acai Berry",
    #                "Fenugreek", "Bromelain", "Valerian", "Diindolylmethane", "Zyflamend", "Wheat germ extract",
    #                "Yunnan Baiyao", "Garcinia gummi-gutta", "HMB", "Oleandrin", "Vitamin A", "Mediterranean Diet",
    #                "Vitamin B6", "Red Yeast Rice", "Shiitake Mushroom", "Nicotinamide", "Manuka Honey", "Rooibos Tea",
    #                "Wheat grass", "Germanium", "Beta-Carotene", "Magnesium", "Scorpion Venom", "Quercetin",
    #                "Synsepalum dulcificum", "Nigella sativa", "Sassafras", "Conjugated Linoleic Acid", "Saw Palmetto",
    #                "Tribulus terrestris", "Chrysanthemum", "Vitamin E", "Blue-green Algae", "Damiana", "Ephedra",
    #                "Gerson Regimen", "Hoodia", "Lentinan", "Colloidal Silver", "Bloodroot", "Cascara", "Forskolin",
    #                "Feverfew", "Alfalfa", "Epimedium", "Noni", "CanCell®", "Salvia divinorum", "Shark Cartilage",
    #                "Zeolite", "Peppermint", "CAAT", "Di Bella Multitherapy", "Petiveria alliacea", "Dimethylsulfoxide",
    #                "Ellagic acid", "Emblica officinalis", "Dehydroepiandrosterone", "Devil's Claw", "GCP", "Mangosteen",
    #                "D-limonene", "Beta-elemene", "Bilberry Fruit", "Burdock", "Camu-camu", "Neem", "Olive Leaf",
    #                "Pelargonium sidoides", "Butcher's Broom", "Passionflower", "Perillyl Alcohol", "Butterbur",
    #                "Glyconutrients", "Pau D'arco", "Sophora flavescens", "Superoxide Dismutase"]

    consumer_questions = ["what is herb/supplement?",
                          "Can herb/supplement cure my cancer?",
                          "Can I take herb/supplement with my cancer treatment?",
                          "Does herb/supplement have side effects?",
                          "Can I take herb/supplement to get my appetite back?"
                          ]

    professional_questions = ["Are there any specific dietary restrictions or considerations that cancer patients "
                              "should be aware of when using herb/supplement?",
                              "Is herb/supplement recommended for managing common side effects of cancer treatment, "
                              "such as nausea, fatigue, or immune system suppression?",
                              "Is herb/supplement known to support cancer patients during treatment, and what evidence "
                              "supports their use?",
                              "What symptoms or side effects I can find helpful using herb/supplement",
                              "what drug should I avoid while taking herb/supplement, due to herb drug interaction?",
                              "What are the major CYP interactions for herb/supplement?"
                              ]

    consumer_questions_herbs = ["Are there any herbs/supplements that can help with my cancer pain?",
                                "Are there any herbs/supplements that can keep my cancer from returning?",
                                "Are there any herbs/supplements that can help me sleep better?"
                                ]

    professional_questions_herbs = ["Evidence for graviola for anti-cancer",
                                    "Can papaya leaf help with platelets",
                                    "Safety of turmeric with HT",
                                    "Evidence for ginseng for energy and/or stress",
                                    "Evidence for rhodiola for energy and/or stress",
                                    "Evidence for maca for energy and/or stress",
                                    "Evidence for ashwagandha for energy and/or stress"
                                ]

    professional_questions_drugs = ["what herbs/supplements should I avoid while taking DRUG, due to herb drug interaction?"]
    drugs = ["Tamoxifen", "Anastrozole", "Imatinib", "Pembrolizumab", "radiation therapy", "chemotherapy"]

    professional_questions_symptoms = ["What are some common herbs/supplements for my SYMPTOM symptoms?"]
    professional_questions_symptoms_herbs = ["Has herb/supplement been studied in clinical trials for SYMPTOM? "
                                             "What were the findings?"]
    symptoms = ["fatigue", "mood/anxiety", "insomnia", "GI", "acid reflux", "constipation", "diarrhea",
                "immune support", "hot flashes", "pain", "loss of appetite", "loss of taste", "vomiting", "nausea",
                "depression", "chemo brain", "numbness", "tingling"]

    hit_api_and_parse(title_list, consumer_questions, consumer_questions_herbs,
                      professional_questions, professional_questions_herbs, professional_questions_drugs, drugs,
                      professional_questions_symptoms, professional_questions_symptoms_herbs, symptoms)

    print(time.perf_counter() - start)



# Can this herb be taken safely taken with this chemotherapy regimen?