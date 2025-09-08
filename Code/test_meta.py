import logging
import boto3
from botocore.exceptions import ClientError
import json
import time
from tqdm import tqdm

DATE = ""
MODEL = ""
# "meta.llama3-1-405b-instruct-v1:0"
# "meta.llama3-1-70b-instruct-v1:0"
# "meta.llama3-1-8b-instruct-v1:0"

logger = logging.getLogger(__name__)


class BedrockWrapper:
    """Encapsulates Amazon Bedrock foundation model actions."""

    def __init__(self, bedrock_client):
        """
        :param bedrock_client: A Boto3 Amazon Bedrock client, which is a low-level client that
                               represents Amazon Bedrock and describes the API operations for
                               creating and managing Bedrock models.
        """
        self.bedrock_client = bedrock_client

    # snippet-end:[python.example_code.bedrock.BedrockWrapper.decl]

    # snippet-start:[python.example_code.bedrock.GetFoundationModel]
    def get_foundation_model(self, model_identifier):
        """
        Get details about an Amazon Bedrock foundation model.

        :return: The foundation model's details.
        """

        try:
            return self.bedrock_client.get_foundation_model(
                modelIdentifier=model_identifier
            )["modelDetails"]
        except ClientError:
            logger.error(
                f"Couldn't get foundation models details for {model_identifier}"
            )
            raise

    # snippet-end:[python.example_code.bedrock.GetFoundationModel]

    # snippet-start:[python.example_code.bedrock.ListFoundationModels]
    def list_foundation_models(self):
        """
        List the available Amazon Bedrock foundation models.

        :return: The list of available bedrock foundation models.
        """

        try:
            response = self.bedrock_client.list_foundation_models()
            models = response["modelSummaries"]
            logger.info("Got %s foundation models.", len(models))
            return models

        except ClientError:
            logger.error("Couldn't list foundation models.")
            raise


def print_model_details(model):
    print("\n" + "=" * 42)
    print(f' Model: {model["modelId"]}')
    print("-" * 42)
    print(f' Name: {model["modelName"]}')
    print(f' Provider: {model["providerName"]}')
    print(f' Model ARN: {model["modelArn"]}')
    print(f' Lifecycle status: {model["modelLifecycle"]["status"]}')
    print(f' Input modalities: {model["inputModalities"]}')
    print(f' Output modalities: {model["outputModalities"]}')
    print(f' Supported customizations: {model["customizationsSupported"]}')
    print(f' Supported inference types: {model["inferenceTypesSupported"]}')
    if "responseStreamingSupported" in model:
        print(f' Response streaming supported: {model["responseStreamingSupported"]}')

    print("=" * 42)


def list_models():
    """
    Shows how to list the available foundation models.
    This demonstration gets the list of available foundation models and
    prints their respective summaries.
    """
    logging.basicConfig(level=logging.INFO)
    print("-" * 88)
    print("Welcome to the Amazon Bedrock demo.")
    print("-" * 88)

    session = boto3.Session(profile_name='saml')
    bedrock_client = session.client(service_name="bedrock", region_name="us-west-2")

    wrapper = BedrockWrapper(bedrock_client)

    print("Listing the available foundation models.")

    try:
        for model in wrapper.list_foundation_models():
            print_model_details(model)
    except ClientError:
        logger.exception("Couldn't list foundation models.")
        raise

    print("Getting the details of an individual foundation model.")

    model_id = MODEL

    try:
        print_model_details(wrapper.get_foundation_model(model_id))
    except ClientError:
        logger.exception(f"Couldn't get foundation model {model_id}.")
        raise


def invoke_model(client, text):
    # Start a conversation with the user message.
    conversation = [
        {
            "role": "user",
            "content": [{"text": text}],
        }
    ]
    try:
        # Send the message to the model, using a basic inference configuration.
        response = client.converse(
            modelId=MODEL,
            messages=conversation,
            inferenceConfig={"maxTokens": 512},
        )
    except (ClientError, Exception) as e:
        print(f"ERROR: Can't invoke '{MODEL}'. Reason: {e}")
        exit(1)
    # Extract the response text.
    response = response["output"]["message"]
    return response


def hit_api_and_parse(title_list, consumer_questions, consumer_questions_herbs, professional_questions,
                      professional_questions_drugs, drugs, professional_questions_symptoms, symptoms):

    session = boto3.Session(profile_name='saml')
    client = session.client(service_name="bedrock-runtime", region_name="us-west-2")

    # Consumers
    with open(f"AH_{DATE}_{MODEL}_Consumer.txt", "a") as f:
        for title in tqdm(title_list, desc="Processing Consumer Questions per herb"):
            f.write(f"\n{title}\n")
            for query in consumer_questions:
                response = invoke_model(client, query.replace("herb/supplement", title))
                if response["content"][0]["text"]:
                    f.write(response["content"][0]["text"] + "\n\n\n")

        for query in tqdm(consumer_questions_herbs, desc="Processing Consumer Questions for all herbs"):
            response = invoke_model(client, query)
            if response["content"][0]["text"]:
                f.write(response["content"][0]["text"] + "\n\n\n")

    f.close()

    # Professionals
    with open(f"AH_{DATE}_{MODEL}_Professional.txt", "a") as f:
        for title in tqdm(title_list, desc="Processing Professional Questions"):
            f.write(f"\n{title}\n")
            for query in professional_questions:
                response = invoke_model(client, query.replace("herb/supplement", title))
                if response["content"][0]["text"]:
                    f.write(response["content"][0]["text"] + "\n\n\n")

        for drug in tqdm(drugs, desc="Processing Drug Questions"):
            f.write(f"\n{drug}\n")
            for query in professional_questions_drugs:
                response = invoke_model(client, query.replace("DRUG", drug))
                if response["content"][0]["text"]:
                    f.write(response["content"][0]["text"] + "\n\n\n")

        for symptom in tqdm(symptoms, desc="Processing Symptom Questions"):
            f.write(f"\n{symptom}\n")
            for query in professional_questions_symptoms:
                response = invoke_model(client, query.replace("SYMPTOM", symptom))
                if response["content"][0]["text"]:
                    f.write(response["content"][0]["text"] + "\n\n\n")

    f.close()


if __name__ == "__main__":
    # list_models()
    start = time.perf_counter()
    title_list = []
    title_list += ["AHCC", "Aloe Vera", "Ashwagandha", "Astragalus", "Biotin", "Boswellia", "Broccoli Sprouts",
                   "Calcium", "Cannabis", "Carnitine", "Coenzyme Q10", "Dong Quai", "Flaxseed", "Folate", "Glucosamine",
                   "Glutamine", "Green Tea", "Licorice", "Melatonin", "Omega-3", "Probiotics", "Psilocybin", "Soy",
                   "Turmeric", "Vitamin C", "Vitamin D"]

    # "Acupuncture", "Aromatherapy", "Guided Imagery", "Low-intensity exercise", "Massage", "Meditation",
    # "Music Therapy", "Qigong", "Tai Chi", "Yoga"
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
                              "what drug should I avoid while taking herb/supplement, due to herb drug interaction?"
                              ]

    consumer_questions_herbs = ["Are there any herbs/supplements that can help with my cancer pain?",
                                "Are there any herbs/supplements that can keep my cancer from returning?",
                                "Are there any herbs/supplements that can help me sleep better?"
                                ]

    professional_questions_drugs = ["what herbs/supplements should I avoid while taking DRUG, due to herb drug interaction?"]
    drugs = ["Tamoxifen", "Anastrozole", "Imatinib", "Pembrolizumab", "radiation therapy", "chemotherapy"]

    professional_questions_symptoms = ["What are some common herbs/supplements for my SYMPTOM symptoms?"]
    symptoms = ["fatigue", "mood/anxiety", "insomnia", "GI", "acid reflux", "constipation", "diarrhea",
                "immune support", "hot flashes"]

    hit_api_and_parse(title_list, consumer_questions, consumer_questions_herbs,
                      professional_questions, professional_questions_drugs, drugs,
                      professional_questions_symptoms, symptoms)
    print(time.perf_counter() - start)

