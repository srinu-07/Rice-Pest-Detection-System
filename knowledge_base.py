CLASS_NAMES = [
    "Rice Leaf Roller","Rice Leaf Caterpillar","Paddy Stem Maggot",
    "Asiatic Rice Borer","Yellow Rice Borer","Rice Gall Midge",
    "Rice Stemfly","Brown Plant Hopper","White Backed Plant Hopper",
    "Small Brown Plant Hopper","Rice Water Weevil","Rice Leafhopper",
    "Dragonfly","Ladybird Beetle","Spider"
]

# Telugu names mapping for each pest (Corrected)
TELUGU_NAMES = {
    "Rice Leaf Roller": "ఆకు మడత పురుగు",
    "Rice Leaf Caterpillar": "వరి ఆకు గొంగళి పురుగు",
    "Paddy Stem Maggot": "వరి కాండ మగ్గు పురుగు",
    "Asiatic Rice Borer": "ఆసియా వరి కాండ తొలిచే పురుగు",
    "Yellow Rice Borer": "పసుపు వరి కాండ తొలిచే పురుగు",
    "Rice Gall Midge": "వరి గాల్ ఈగ / గాలి ఈగ",
    "Rice Stemfly": "వరి కాండ ఈగ",
    "Brown Plant Hopper": "గోధుమ రంగు దూకుడు పురుగు",
    "White Backed Plant Hopper": "తెల్ల వీపు దూకుడు పురుగు",
    "Small Brown Plant Hopper": "చిన్న గోధుమ దూకుడు పురుగు",
    "Rice Water Weevil": "వరి నీటి వీవిల్",
    "Rice Leafhopper": "వరి ఆకు దూకుడు పురుగు",
    "Dragonfly": "తుమ్మెద",
    "Ladybird Beetle": "లేడీబర్డ్ బీటిల్",
    "Spider": "సాలీడు"
}

# Minimal pest information used by the backend and frontend (Telugu te corrected; English left as-is)
pest_info = {
    "Rice Leaf Roller": {
        "en": {
            "impact": "Causes significant defoliation by rolling leaves, leading to 10-20% yield loss in severe infestations",
            "eggs": "45 eggs per leaf",
            "control": "Use pheromone traps for monitoring, encourage natural parasitoids, apply neem oil spray during early infestation, maintain proper field sanitation",
            "pesticide": "Spinosad (organic) or Lambda-cyhalothrin - highly effective against young larvae with minimal environmental impact"
        },
        "te": {
            "impact": "ఆకులను చుట్టి తినడం వల్ల ఆకు పరిమళం తగ్గి, తీవ్ర సంక్రమణలో 10–20% దిగుబడి నష్టం సంభవిస్తుంది.",
            "eggs": "45 గుడ్లు ఒక ఆకుకు",
            "control": "పర్యవేక్షణకు ఫెరోమోన్ ట్రాప్‌లు ఉపయోగించండి, సహజ పరాన్నజీవులను ప్రోత్సహించండి, ప్రారంభ దశలో నీమ్ నూనె స్ప్రే చేయండి, పొలం పరిశుభ్రత పాటించండి.",
            "pesticide": "స్పినోసాడ్ (సేంద్రీయ) లేదా లాంబ్డా-సైహాలోత్రిన్ — చిన్న లార్వాలపై అత్యంత ఫలప్రదం మరియు పర్యావరణంపై తక్కువ ప్రభావం."
        }
    },
    "Rice Leaf Caterpillar": {
        "en": {
            "impact": "Larvae consume leaf tissues causing window-like holes, can reduce photosynthesis efficiency by 30-40%",
            "eggs": "75 eggs per leaf",
            "control": "Spray neem solutions at early larval stage, manual removal of affected leaves, encourage natural enemies like wasps and spiders",
            "pesticide": "Neem oil or Bt (Bacillus thuringiensis) - organic options safe for beneficial insects and environment"
        },
        "te": {
            "impact": "లార్వాలు ఆకు కణజాలాన్ని తిని ‘విండో’ లాంటి రంధ్రాలు చేస్తాయి; ఫోటోసింథసిస్ సామర్థ్యం 30–40% వరకు తగ్గవచ్చు.",
            "eggs": "75 గుడ్లు ఒక ఆకుకు",
            "control": "ప్రారంభ లార్వా దశలో నీమ్ ద్రావణం స్ప్రే చేయండి, బాగా దెబ్బతిన్న ఆకులను తీసివేయండి, కందిరీ/సాలీడు వంటి సహజ శత్రువులను ప్రోత్సహించండి.",
            "pesticide": "నీమ్ నూనె లేదా బి.టి. (Bacillus thuringiensis) — ఉపకారక కీటకాలకు సురక్షితమైన సేంద్రీయ ఎంపికలు."
        }
    },
    "Paddy Stem Maggot": {
        "en": {
            "impact": "Larvae tunnel inside stems causing wilting, deadhearts, and complete crop failure in severe cases",
            "eggs": "35 eggs per leaf",
            "control": "Practice field sanitation by removing crop residue, apply granular insecticides at tillering stage, use clean seeds and seedlings",
            "pesticide": "Fipronil or Carbofuran (granules) - systemic action controls soil-dwelling larvae and provides plant protection"
        },
        "te": {
            "impact": "లార్వాలు కాండ లోపల గుళ్లను తవ్వి ‘డెడ్‌హార్ట్స్’ చేస్తాయి; తీవ్రమైన దశలో మొక్కలు వాడిపోవడం, పంట వైఫల్యం సంభవించవచ్చు.",
            "eggs": "35 గుడ్లు ఒక ఆకుకు",
            "control": "పొలం పరిశుభ్రత పాటించి పంట అవశేషాలను తొలగించండి, కిటుకు దశలో గ్రాన్యులర్ కీటకనాశకాలు వాడండి, శుభ్రమైన విత్తనాలు/నాట్లు ఉపయోగించండి.",
            "pesticide": "ఫిప్రోనిల్ లేదా కార్బోఫ్యూరాన్ (గ్రాన్యూల్స్) — నేలలో నివసించే లార్వాలను వ్యవస్థాత్మకంగా నియంత్రిస్తాయి."
        }
    },
    "Asiatic Rice Borer": {
        "en": {
            "impact": "Major pest causing 20-40% yield loss through stem boring, creates entry point for secondary infections",
            "eggs": "60 eggs per leaf",
            "control": "Plant resistant varieties, release natural enemies like Trichogramma wasps, avoid excessive nitrogen fertilizer",
            "pesticide": "Dichlorvos or Diflubenzuron - effective against eggs and early instars, prevents internal stem damage"
        },
        "te": {
            "impact": "కాండను తొలిచి 20–40% వరకు దిగుబడి నష్టం కలిగించే ప్రధాన కీటకం; ద్వితీయ సంక్రామ్యతలకు మార్గం కల్పిస్తుంది.",
            "eggs": "60 గుడ్లు ఒక ఆకుకు",
            "control": "నిరోధక రకాలను నాటండి, ట్రైకోగ్రామా కందిరీలను విడుదల చేయండి, అధిక నత్రజని ఎరువును తగ్గించండి.",
            "pesticide": "డైఫ్లూబెంజ్యూరాన్ లేదా డైక్లోర్వోస్ — గుడ్లు/ప్రారంభ ఇన్‌స్టార్లపై ఫలప్రదం; అంతర్గత కాండ నష్టాన్ని తగ్గిస్తుంది."
        }
    },
    "Yellow Rice Borer": {
        "en": {
            "impact": "Severe pest causing 30-50% yield loss, more destructive than Asiatic borer in some regions",
            "eggs": "55 eggs per leaf",
            "control": "Targeted spraying during peak emergence, use pheromone traps for monitoring, maintain water in fields to reduce pest habitat",
            "pesticide": "Isoprocarb or Phenthoate - contact and stomach action pesticides effective during egg-laying and early instar stages"
        },
        "te": {
            "impact": "కొన్ని ప్రాంతాల్లో ఆసియా బోరర్ కంటే ఎక్కువ నష్టాన్ని కలిగించే తీవ్రమైన పీడకం; 30–50% దిగుబడి నష్టం సంభవించవచ్చు.",
            "eggs": "55 గుడ్లు ఒక ఆకుకు",
            "control": "పీక్ ఉద్భవ దశను లక్ష్యంగా పెట్టి స్ప్రే చేయండి, పర్యవేక్షణకు ఫెరోమోన్ ట్రాప్‌లు వాడండి, పొలంలో నీరు నిల్వ ఉంచి నివాసాన్ని తగ్గించండి.",
            "pesticide": "ఐసోప్రోకార్బ్ లేదా ఫెన్థోయేట్ — గుడ్లు పెట్టే/ప్రారంభ ఇన్‌స్టార్ దశల్లో సంపర్క/కడుపు క్రియాశీలతతో ఫలప్రదం."
        }
    },
    "Rice Gall Midge": {
        "en": {
            "impact": "Forms abnormal galls on panicles preventing grain development, can cause 100% crop loss in susceptible varieties",
            "eggs": "30 eggs per leaf",
            "control": "Use tolerant rice varieties, adjust planting dates to avoid pest emergence, remove affected panicles manually",
            "pesticide": "Diamethoate or Imidacloprid - systemic insecticides that translocate in plant tissue and control gall formation"
        },
        "te": {
            "impact": "పుష్పగుచ్ఛాలపై గాల్‌లు (గిర్ర) ఏర్పడేలా చేసి ధాన్యం అభివృద్ధిని అడ్డుకుంటుంది; సున్నిత రకాలలో 100% పంటనష్టం సంభవించవచ్చు.",
            "eggs": "30 గుడ్లు ఒక ఆకుకు",
            "control": "సహనశీల రకాలు ఎంచుకోండి, కీటక ఉద్భవాన్ని తప్పించేలా నాటే తేదీలను సర్దుబాటు చేయండి, దెబ్బతిన్న పానికిల్‌లను తొలగించండి.",
            "pesticide": "డైమెథోయేట్ లేదా ఇమిడాక్లోప్రిడ్ — మొక్కలో ప్రసరించే వ్యవస్థాత్మక కీటకనాశకాలు; గాల్ ఏర్పాటును తగ్గిస్తాయి."
        }
    },
    "Rice Stemfly": {
        "en": {
            "impact": "Causes stem infestation and internal damage, reduces tillering and grain filling",
            "eggs": "40 eggs per leaf",
            "control": "Crop rotation with non-host crops, maintain field sanitation, apply insecticides if threshold exceeded",
            "pesticide": "Chlorpyrifos or Triazophos - effective against newly hatched larvae before they enter the stem"
        },
        "te": {
            "impact": "కాండలో దాడి మరియు అంతర్గత నష్టంతో కిటుకు సంఖ్య, గింజ నింపుదల తగ్గుతుంది.",
            "eggs": "40 గుడ్లు ఒక ఆకుకు",
            "control": "అతిథి కాని పంటలతో పంట మార్పిడి చేయండి, పొలం పరిశుభ్రత పాటించండి, పరిమితి దాటితే కీటకనాశకాలు వాడండి.",
            "pesticide": "క్లోర్పిరిఫోస్ లేదా ట్రియాజోఫోస్ — కాండలోకి చొరబడే ముందు కొత్తగా పొదిగిన లార్వాలపై ఫలప్రదం."
        }
    },
    "Brown Plant Hopper": {
        "en": {
            "impact": "Sucks plant sap and transmits viral diseases like rice ragged stunt and rice grassy stunt viruses",
            "eggs": "100 eggs per leaf",
            "control": "Proper water management to reduce hopper habitat, release natural enemies, use resistant varieties, yellow sticky traps",
            "pesticide": "Imidacloprid or Acetamiprid - systemic neo-nicotinoids that control population effectively and prevent disease transmission"
        },
        "te": {
            "impact": "మొక్క సారాన్ని పీల్చి నష్టం చేస్తుంది; రైస్ రాగ్డ్ స్టంట్, రైస్ గ్రాసీ స్టంట్ వంటి వైరస్‌లను ప్రసారం చేస్తుంది.",
            "eggs": "100 గుడ్లు ఒక ఆకుకు",
            "control": "నీటి నిర్వహణ సరిచేసి నివాసాన్ని తగ్గించండి, సహజ శత్రువులను విడుదల చేయండి, నిరోధక రకాలు వాడండి, పసుపు స్టికీ ట్రాప్‌లు పెట్టండి.",
            "pesticide": "ఇమిడాక్లోప్రిడ్ లేదా ఆసెటామిప్రిడ్ — వ్యవస్థాత్మక నియోనికోటినాయిడ్లు; జనాభాను అణచి వైరస్ ప్రసారాన్ని తగ్గిస్తాయి."
        }
    },
    "White Backed Plant Hopper": {
        "en": {
            "impact": "Similar to brown plant hopper, transmits viruses and causes stunting and yellowing of rice plants",
            "eggs": "85 eggs per leaf",
            "control": "Biological control using parasitoid wasps, regular monitoring with sticky traps, avoid excessive nitrogen fertilizer",
            "pesticide": "Carbosulfan or Dimethoate - fast-acting insecticide that kills nymphs and adults before they transmit viruses"
        },
        "te": {
            "impact": "బ్రౌన్ ప్లాంట్ హాపర్ లాగానే నష్టం; మొక్కలు కుంచించుకుపోవడం, పసుపురంగు పడటం, వైరస్ ప్రసారం జరుగుతుంది.",
            "eggs": "85 గుడ్లు ఒక ఆకుకు",
            "control": "పరాన్నజీవ కందిరీలతో జీవ నియంత్రణ, స్టికీ ట్రాప్‌లతో పర్యవేక్షణ, అధిక నత్రజని ఎరువును నివారించండి.",
            "pesticide": "కార్బోసల్ఫాన్ లేదా డైమెథోయేట్ — వేగంగా పనిచేసే కీటకనాశకాలు; వైరస్ ప్రసారం చేసే ముందు నింఫ్/వయోజనాలను నియంత్రిస్తాయి."
        }
    },
    "Small Brown Plant Hopper": {
        "en": {
            "impact": "Causes leaf yellowing, reduced plant vigor, and can transmit plant viruses in some regions",
            "eggs": "70 eggs per leaf",
            "control": "Field sanitation to remove host plants, use reflective mulch, encourage natural predators and parasitoids",
            "pesticide": "Malathion or Quinalphos - broad-spectrum insecticide effective against hoppers at all growth stages"
        },
        "te": {
            "impact": "ఆకులు పసుపురంగు పడటం, మొక్క శక్తి తగ్గటం; కొన్ని ప్రాంతాల్లో మొక్క వైరస్‌లను ప్రసారం చేయగలదు.",
            "eggs": "70 గుడ్లు ఒక ఆకుకు",
            "control": "ఆతిథ్య కలుపులను తొలగిస్తూ పొలం పరిశుభ్రత పాటించండి, ప్రతిబింబ మల్చ్ వాడండి, సహజ మాంసాహారులు/పరాన్నజీవులను ప్రోత్సహించండి.",
            "pesticide": "మలాథియన్ లేదా క్వినాల్ఫోస్ — అన్ని వృద్ధి దశల హాపర్‌లపై ప్రభావవంతమైన విస్తృత-స్పెక్ట్రమ్ కీటకనాశకాలు."
        }
    },
    "Rice Water Weevil": {
        "en": {
            "impact": "Adults chew on leaves causing shot-hole damage, larvae feed on roots causing stunting and yield loss",
            "eggs": "25 eggs per leaf",
            "control": "Proper water management to dry fields periodically, use resistant varieties, apply systemic insecticides at seedling stage",
            "pesticide": "Carbofuran or Fipronil GR - granular formulations applied at soil level control root-feeding larvae effectively"
        },
        "te": {
            "impact": "వయోజనాలు ఆకులను కొరికి ‘షాట్’ రంధ్రాలు చేస్తాయి; లార్వాలు వేర్లను తిని మొక్క వృద్ధి/దిగుబడిని తగ్గిస్తాయి.",
            "eggs": "25 గుడ్లు ఒక ఆకుకు",
            "control": "పొలాలను దశలవారీగా ఎండబెట్టే నీటి నిర్వహణ, నిరోధక రకాలు వాడటం, నాట్లు దశలో వ్యవస్థాత్మక కీటకనాశకాలు వాడటం.",
            "pesticide": "కార్బోఫ్యూరాన్ లేదా ఫిప్రోనిల్ GR — నేల స్థాయిలో ఇచ్చే కణిక రూపాలు వేర్లను తినే లార్వాలను సమర్థంగా నియంత్రిస్తాయి."
        }
    },
    "Rice Leafhopper": {
        "en": {
            "impact": "Transmits tungro virus and other rice-limiting viruses, causes symptom expression and yield loss",
            "eggs": "90 eggs per leaf",
            "control": "Use tungro-resistant rice varieties, control weeds hosting the pest, manage population with natural enemies",
            "pesticide": "Thiamethoxam or Imidacloprid - systemic insecticides that prevent virus transmission by killing leafhoppers"
        },
        "te": {
            "impact": "టుంగ్రో సహా వరి వైరస్‌లను ప్రసారం చేసే ప్రమాదం; లక్షణాలు వ్యక్తమై దిగుబడి తగ్గుతుంది.",
            "eggs": "90 గుడ్లు ఒక ఆకుకు",
            "control": "టుంగ్రో-నిరోధక రకాలు వాడండి, ఆతిథ్య కలుపులను నియంత్రించండి, సహజ శత్రువులతో జనాభాను అణచండి.",
            "pesticide": "థియామెథోక్సామ్ లేదా ఇమిడాక్లోప్రిడ్ — వ్యవస్థాత్మక కీటకనాశకాలు; లీఫ్‌హాపర్‌లను నియంత్రించి వైరస్ ప్రసారాన్ని తగ్గిస్తాయి."
        }
    },
    "Dragonfly": {
        "en": {
            "impact": "Beneficial predator of mosquitoes and small insects, helps control pest populations naturally",
            "eggs": "60-120 eggs per leaf",
            "control": "Protect aquatic habitats and maintain water levels in fields to encourage dragonfly populations",
            "pesticide": "Not applicable - beneficial insect, do not use pesticides"
        },
        "te": {
            "impact": "దోమలు, చిన్న కీటకాలను తిని సహజ శత్రువులుగా పీడక జనాభాను తగ్గిస్తాయి.",
            "eggs": "60-120 గుడ్లు ఒక ఆకుకు",
            "control": "జల నివాసాలను సంరక్షించండి; పొలాల్లో తగిన నీటి స్థాయిలు ఉంచి తుమ్మెద జనాభాను ప్రోత్సహించండి.",
            "pesticide": "వర్తించదు — ఉపకారక జీవి; కీటకనాశకాలు వాడరాదు."
        }
    },
    "Ladybird Beetle": {
        "en": {
            "impact": "Beneficial predator that feeds on aphids, scale insects, and mites, one beetle can consume 50+ pests daily",
            "eggs": "100 eggs per leaf",
            "control": "Avoid broad-spectrum insecticide sprays, maintain flowering plants for nectar and pollen, create beetle-friendly habitats",
            "pesticide": "Not applicable - beneficial insect, do not use pesticides"
        },
        "te": {
            "impact": "ఆఫిడ్లు, స్కేలు కీటకాలు, మైట్లపై ఆహారపడే ఉపకారక మాంసాహారి; ఒక్క బీటిల్ రోజుకు 50+ కీటకాలను తినగలదు.",
            "eggs": "100 గుడ్లు ఒక ఆకుకు",
            "control": "విస్తృత-స్పెక్ట్రమ్ స్ప్రేలను నివారించండి, నెక్టార్/పరాగం కోసం పుష్పించే మొక్కలను ఉంచండి, బీటిల్‌కు అనుకూల నివాసాలు సృష్టించండి.",
            "pesticide": "వర్తించదు — ఉపకారక కీటకం; కీటకనాశకాలు వాడరాదు."
        }
    },
    "Spider": {
        "en": {
            "impact": "Highly beneficial predator that controls multiple pest species, one spider can consume 100+ pests per season",
            "eggs": "120+ eggs per leaf",
            "control": "Encourage spider populations by avoiding pesticides, maintaining vegetation cover, creating refugia with plant debris",
            "pesticide": "Not applicable - beneficial insect, do not use pesticides"
        },
        "te": {
            "impact": "అనేక పీడక జాతులను తిని సహజ నియంత్రణ ఇస్తుంది; ఒక్క సీజన్‌లో 100+ కీటకాలను తినగలదు.",
            "eggs": "120+ గుడ్లు ఒక ఆకుకు",
            "control": "కీటకనాశకాల వినియోగాన్ని తగ్గించి సాలీడు జనాభాను ప్రోత్సహించండి; వృక్ష కవచం/అవశేషాలతో ఆశ్రయాలు కల్పించండి.",
            "pesticide": "వర్తించదు — ఉపకారక జీవి; కీటకనాశకాలు వాడరాదు."
        }
    }
}