window.DATAFORGE = {
  "datasets": [
    {
      "summary": {
        "dataset": "phishing",
        "selected_model": "extra_trees",
        "criterion": "training CV average precision (non-dummy models)",
        "cv_average_precision": 0.9982946751150524,
        "folds": 3,
        "tuned": true,
        "dummy_cv_average_precision": 0.4200898853156026,
        "accuracy": 0.9850510163726963,
        "balanced_accuracy": 0.9836360486203986,
        "precision": 0.9996415770609319,
        "recall": 0.9675628794449262,
        "f1": 0.9833406787130895,
        "roc_auc": 0.9974014839728063,
        "average_precision": 0.9982036248269788,
        "brier_score": 0.022963749035861035,
        "threshold": 0.5,
        "confusion_matrix": [
          [
            6876,
            2
          ],
          [
            187,
            5578
          ]
        ],
        "test_rows": 12643,
        "positive_prevalence": 0.4559835482084948,
        "dummy_test_average_precision": 0.4559835482084948
      },
      "dataset": {
        "dataset": "phishing",
        "uci_id": 967,
        "source": "https://archive.ics.uci.edu/dataset/967/phiusil-phishing-url-dataset",
        "positive_class": "phishing",
        "source_rows": 235795,
        "downloaded_rows_used_before_cleaning": 60000,
        "clean_rows": 59978,
        "train_rows": 47335,
        "test_rows": 12643,
        "features": [
          "url_length",
          "host_length",
          "path_length",
          "query_length",
          "dot_count",
          "hyphen_count",
          "digit_count",
          "at_count",
          "percent_count",
          "slash_count",
          "https",
          "subdomain_count",
          "has_query",
          "host_digit_count"
        ],
        "group_split": true,
        "phishing_cap": 60000,
        "seed": 42
      },
      "leaderboard": [
        {
          "model": "extra_trees",
          "cv_average_precision": "0.9982946751150524",
          "cv_ap_std": "0.00011527684054896001",
          "cv_roc_auc": "0.9979716489014506",
          "cv_f1": "0.9846397591194921",
          "cv_balanced_accuracy": "0.9850771731157127",
          "cv_accuracy": "0.9875928632368068",
          "seconds": "9.65",
          "params": "{\"model__max_depth\": 12}"
        },
        {
          "model": "random_forest",
          "cv_average_precision": "0.9981819819172429",
          "cv_ap_std": "0.0002113489316945823",
          "cv_roc_auc": "0.9977364722238913",
          "cv_f1": "0.9950834223153032",
          "cv_balanced_accuracy": "0.9952732583051151",
          "cv_accuracy": "0.9958833648791813",
          "seconds": "8.59",
          "params": "{\"model__max_depth\": 12}"
        },
        {
          "model": "hist_gradient",
          "cv_average_precision": "0.9981626119235106",
          "cv_ap_std": "0.0001487047859199546",
          "cv_roc_auc": "0.9977459964214596",
          "cv_f1": "0.9952381639695487",
          "cv_balanced_accuracy": "0.9954048338096149",
          "cv_accuracy": "0.9960107485616968",
          "seconds": "4.96",
          "params": "{\"model__max_leaf_nodes\": 15}"
        },
        {
          "model": "logistic",
          "cv_average_precision": "0.99721761314798",
          "cv_ap_std": "0.00018853368067035448",
          "cv_roc_auc": "0.9964546310146062",
          "cv_f1": "0.9922438218176075",
          "cv_balanced_accuracy": "0.9923515476627861",
          "cv_accuracy": "0.9935230275518515",
          "seconds": "1.51",
          "params": "{\"model__C\": 0.1}"
        },
        {
          "model": "decision_tree",
          "cv_average_precision": "0.9955243410202534",
          "cv_ap_std": "0.0006142167390366036",
          "cv_roc_auc": "0.9958698171451782",
          "cv_f1": "0.9946170487009215",
          "cv_balanced_accuracy": "0.9949090684688264",
          "cv_accuracy": "0.9955001807537984",
          "seconds": "1.35",
          "params": "{\"model__max_depth\": 12}"
        },
        {
          "model": "dummy",
          "cv_average_precision": "0.4200898853156026",
          "cv_ap_std": "0.014680433663945351",
          "cv_roc_auc": "0.5",
          "cv_f1": "0.0",
          "cv_balanced_accuracy": "0.5",
          "cv_accuracy": "0.5799101146843975",
          "seconds": "3.02",
          "params": "{}"
        }
      ],
      "importance": [
        {
          "feature": "https",
          "importance_mean": "0.25086678925860656",
          "importance_std": "0.0021469737368702744"
        },
        {
          "feature": "subdomain_count",
          "importance_mean": "0.02063379495049415",
          "importance_std": "0.001829310167131523"
        },
        {
          "feature": "host_digit_count",
          "importance_mean": "0.01223935633887189",
          "importance_std": "0.0008623748559472795"
        },
        {
          "feature": "slash_count",
          "importance_mean": "0.009872674487839128",
          "importance_std": "0.0011394390978107637"
        },
        {
          "feature": "has_query",
          "importance_mean": "0.006060510522821083",
          "importance_std": "0.00044521885697902804"
        },
        {
          "feature": "host_length",
          "importance_mean": "0.00157843926582187",
          "importance_std": "3.913207208802499e-05"
        },
        {
          "feature": "digit_count",
          "importance_mean": "0.0005373586601284212",
          "importance_std": "0.00013156398812189644"
        },
        {
          "feature": "path_length",
          "importance_mean": "0.0004548065478156745",
          "importance_std": "0.00021670566891092495"
        },
        {
          "feature": "url_length",
          "importance_mean": "0.00035029490874808705",
          "importance_std": "0.00012163935454463278"
        },
        {
          "feature": "dot_count",
          "importance_mean": "8.868639524928223e-05",
          "importance_std": "7.5185044033661e-05"
        },
        {
          "feature": "hyphen_count",
          "importance_mean": "8.380823395507757e-05",
          "importance_std": "8.662804224843524e-05"
        },
        {
          "feature": "at_count",
          "importance_mean": "8.217078927086341e-05",
          "importance_std": "5.300886013686513e-05"
        },
        {
          "feature": "query_length",
          "importance_mean": "1.770810042430367e-05",
          "importance_std": "3.5964706365463697e-06"
        },
        {
          "feature": "percent_count",
          "importance_mean": "4.14898457394101e-06",
          "importance_std": "1.6820786768093325e-06"
        }
      ],
      "schema": {
        "url_length": {
          "kind": "number",
          "nullable": true
        },
        "host_length": {
          "kind": "number",
          "nullable": true
        },
        "path_length": {
          "kind": "number",
          "nullable": true
        },
        "query_length": {
          "kind": "number",
          "nullable": true
        },
        "dot_count": {
          "kind": "number",
          "nullable": true
        },
        "hyphen_count": {
          "kind": "number",
          "nullable": true
        },
        "digit_count": {
          "kind": "number",
          "nullable": true
        },
        "at_count": {
          "kind": "number",
          "nullable": true
        },
        "percent_count": {
          "kind": "number",
          "nullable": true
        },
        "slash_count": {
          "kind": "number",
          "nullable": true
        },
        "https": {
          "kind": "number",
          "nullable": true
        },
        "subdomain_count": {
          "kind": "number",
          "nullable": true
        },
        "has_query": {
          "kind": "number",
          "nullable": true
        },
        "host_digit_count": {
          "kind": "number",
          "nullable": true
        }
      }
    },
    {
      "summary": {
        "dataset": "shoppers",
        "selected_model": "hist_gradient",
        "criterion": "training CV average precision (non-dummy models)",
        "cv_average_precision": 0.3674474700740682,
        "folds": 3,
        "tuned": true,
        "dummy_cv_average_precision": 0.15628838868920555,
        "accuracy": 0.688652191724703,
        "balanced_accuracy": 0.7088379709562665,
        "precision": 0.29936305732484075,
        "recall": 0.7382198952879581,
        "f1": 0.4259818731117825,
        "roc_auc": 0.7863339088511935,
        "average_precision": 0.3661435612531187,
        "brier_score": 0.18372677968582013,
        "threshold": 0.5,
        "confusion_matrix": [
          [
            1399,
            660
          ],
          [
            100,
            282
          ]
        ],
        "test_rows": 2441,
        "positive_prevalence": 0.15649324047521507,
        "dummy_test_average_precision": 0.15649324047521507
      },
      "dataset": {
        "dataset": "shoppers",
        "uci_id": 468,
        "source": "https://archive.ics.uci.edu/dataset/468/online",
        "positive_class": "purchase",
        "source_rows": 12330,
        "downloaded_rows_used_before_cleaning": 12330,
        "clean_rows": 12205,
        "train_rows": 9764,
        "test_rows": 2441,
        "features": [
          "administrative",
          "administrative_duration",
          "informational",
          "informational_duration",
          "productrelated",
          "productrelated_duration",
          "bouncerates",
          "exitrates",
          "specialday",
          "month",
          "operatingsystems",
          "browser",
          "region",
          "traffictype",
          "visitortype",
          "weekend"
        ],
        "group_split": false,
        "phishing_cap": null,
        "seed": 42
      },
      "leaderboard": [
        {
          "model": "hist_gradient",
          "cv_average_precision": "0.3674474700740682",
          "cv_ap_std": "0.014449977854684463",
          "cv_roc_auc": "0.7688402070299137",
          "cv_f1": "0.41525271852846385",
          "cv_balanced_accuracy": "0.6922504984958247",
          "cv_accuracy": "0.7005317650716861",
          "seconds": "5.43",
          "params": "{\"model__max_leaf_nodes\": 15}"
        },
        {
          "model": "random_forest",
          "cv_average_precision": "0.36282674279625615",
          "cv_ap_std": "0.01588633955475398",
          "cv_roc_auc": "0.7659840960896792",
          "cv_f1": "0.39755524952455906",
          "cv_balanced_accuracy": "0.6555209513703247",
          "cv_accuracy": "0.7655662840110766",
          "seconds": "9.49",
          "params": "{\"model__max_depth\": 12}"
        },
        {
          "model": "extra_trees",
          "cv_average_precision": "0.3353704106606192",
          "cv_ap_std": "0.022961345122422445",
          "cv_roc_auc": "0.7461814434140317",
          "cv_f1": "0.3963810852981598",
          "cv_balanced_accuracy": "0.6672893637006841",
          "cv_accuracy": "0.7165094848799273",
          "seconds": "5.89",
          "params": "{\"model__max_depth\": 12}"
        },
        {
          "model": "logistic",
          "cv_average_precision": "0.3238072673667522",
          "cv_ap_std": "0.011673345828335402",
          "cv_roc_auc": "0.7441217801281422",
          "cv_f1": "0.38854674324569877",
          "cv_balanced_accuracy": "0.6773334292041624",
          "cv_accuracy": "0.6402076958493875",
          "seconds": "0.98",
          "params": "{\"model__C\": 0.1}"
        },
        {
          "model": "decision_tree",
          "cv_average_precision": "0.3014480830347847",
          "cv_ap_std": "0.015841413237506263",
          "cv_roc_auc": "0.7321758997745088",
          "cv_f1": "0.38060617054892826",
          "cv_balanced_accuracy": "0.6707560164691415",
          "cv_accuracy": "0.624125397989823",
          "seconds": "0.84",
          "params": "{\"model__max_depth\": 6}"
        },
        {
          "model": "dummy",
          "cv_average_precision": "0.15628838868920555",
          "cv_ap_std": "0.00012221534399748586",
          "cv_roc_auc": "0.5",
          "cv_f1": "0.0",
          "cv_balanced_accuracy": "0.5",
          "cv_accuracy": "0.8437116113107944",
          "seconds": "0.3",
          "params": "{}"
        }
      ],
      "importance": [
        {
          "feature": "productrelated_duration",
          "importance_mean": "0.0775082322435945",
          "importance_std": "0.008188061236609673"
        },
        {
          "feature": "exitrates",
          "importance_mean": "0.07715534086262049",
          "importance_std": "0.011408278685785568"
        },
        {
          "feature": "month",
          "importance_mean": "0.06049668472216807",
          "importance_std": "0.010672173726497564"
        },
        {
          "feature": "productrelated",
          "importance_mean": "0.024696560883433843",
          "importance_std": "0.0007558894498058554"
        },
        {
          "feature": "visitortype",
          "importance_mean": "0.010730903542843636",
          "importance_std": "0.00376020818242373"
        },
        {
          "feature": "traffictype",
          "importance_mean": "0.009190795291754594",
          "importance_std": "0.009069357440841697"
        },
        {
          "feature": "operatingsystems",
          "importance_mean": "0.007645346969261928",
          "importance_std": "0.00303673782660996"
        },
        {
          "feature": "bouncerates",
          "importance_mean": "0.006443200043130297",
          "importance_std": "0.00281604721107527"
        },
        {
          "feature": "administrative_duration",
          "importance_mean": "0.0029419662275766236",
          "importance_std": "0.0016445442522862086"
        },
        {
          "feature": "administrative",
          "importance_mean": "0.002359098370725695",
          "importance_std": "0.0028762735101281974"
        },
        {
          "feature": "informational",
          "importance_mean": "0.0013808461123275273",
          "importance_std": "0.000756775756496039"
        },
        {
          "feature": "weekend",
          "importance_mean": "0.0013229425114970976",
          "importance_std": "0.0005304524911330465"
        },
        {
          "feature": "specialday",
          "importance_mean": "0.00017365040910077845",
          "importance_std": "0.0020875551167397464"
        },
        {
          "feature": "browser",
          "importance_mean": "-3.6200969100822857e-05",
          "importance_std": "0.001388986380782766"
        },
        {
          "feature": "region",
          "importance_mean": "-0.0019952357297081482",
          "importance_std": "0.001638696499440263"
        },
        {
          "feature": "informational_duration",
          "importance_mean": "-0.006253395538098172",
          "importance_std": "0.001486810258044245"
        }
      ],
      "schema": {
        "administrative": {
          "kind": "number",
          "nullable": true
        },
        "administrative_duration": {
          "kind": "number",
          "nullable": true
        },
        "informational": {
          "kind": "number",
          "nullable": true
        },
        "informational_duration": {
          "kind": "number",
          "nullable": true
        },
        "productrelated": {
          "kind": "number",
          "nullable": true
        },
        "productrelated_duration": {
          "kind": "number",
          "nullable": true
        },
        "bouncerates": {
          "kind": "number",
          "nullable": true
        },
        "exitrates": {
          "kind": "number",
          "nullable": true
        },
        "specialday": {
          "kind": "number",
          "nullable": true
        },
        "month": {
          "kind": "category",
          "nullable": true
        },
        "operatingsystems": {
          "kind": "category",
          "nullable": true
        },
        "browser": {
          "kind": "category",
          "nullable": true
        },
        "region": {
          "kind": "category",
          "nullable": true
        },
        "traffictype": {
          "kind": "category",
          "nullable": true
        },
        "visitortype": {
          "kind": "category",
          "nullable": true
        },
        "weekend": {
          "kind": "category",
          "nullable": true
        }
      }
    },
    {
      "summary": {
        "dataset": "maintenance",
        "selected_model": "hist_gradient",
        "criterion": "training CV average precision (non-dummy models)",
        "cv_average_precision": 0.7876730633670234,
        "folds": 3,
        "tuned": true,
        "dummy_cv_average_precision": 0.03387498543177227,
        "accuracy": 0.979,
        "balanced_accuracy": 0.8827183047131897,
        "precision": 0.6625,
        "recall": 0.7794117647058824,
        "f1": 0.7162162162162162,
        "roc_auc": 0.9690582754841067,
        "average_precision": 0.8329413261115051,
        "brier_score": 0.015302233487794161,
        "threshold": 0.5,
        "confusion_matrix": [
          [
            1905,
            27
          ],
          [
            15,
            53
          ]
        ],
        "test_rows": 2000,
        "positive_prevalence": 0.034,
        "dummy_test_average_precision": 0.034
      },
      "dataset": {
        "dataset": "maintenance",
        "uci_id": 601,
        "source": "https://archive.ics.uci.edu/dataset/601/ai4i",
        "positive_class": "machine failure",
        "source_rows": 10000,
        "downloaded_rows_used_before_cleaning": 10000,
        "clean_rows": 10000,
        "train_rows": 8000,
        "test_rows": 2000,
        "features": [
          "type",
          "air_temperature",
          "process_temperature",
          "rotational_speed",
          "torque",
          "tool_wear"
        ],
        "group_split": false,
        "phishing_cap": null,
        "seed": 42
      },
      "leaderboard": [
        {
          "model": "hist_gradient",
          "cv_average_precision": "0.7876730633670234",
          "cv_ap_std": "0.022727222509880775",
          "cv_roc_auc": "0.9637533700102994",
          "cv_f1": "0.7200319521748093",
          "cv_balanced_accuracy": "0.8721445764193273",
          "cv_accuracy": "0.9800003431679066",
          "seconds": "1.97",
          "params": "{\"model__max_leaf_nodes\": 31}"
        },
        {
          "model": "random_forest",
          "cv_average_precision": "0.7371652578321869",
          "cv_ap_std": "0.02769304151914585",
          "cv_roc_auc": "0.9663094153041131",
          "cv_f1": "0.5462911483890601",
          "cv_balanced_accuracy": "0.696700325494234",
          "cv_accuracy": "0.9779997961620138",
          "seconds": "3.61",
          "params": "{\"model__max_depth\": null}"
        },
        {
          "model": "extra_trees",
          "cv_average_precision": "0.6928671566505112",
          "cv_ap_std": "0.00942313672307056",
          "cv_roc_auc": "0.9549891469960864",
          "cv_f1": "0.47703317446967564",
          "cv_balanced_accuracy": "0.6600921119357622",
          "cv_accuracy": "0.9762498742420888",
          "seconds": "2.52",
          "params": "{\"model__max_depth\": null}"
        },
        {
          "model": "logistic",
          "cv_average_precision": "0.4429531750744246",
          "cv_ap_std": "0.026782166082193744",
          "cv_roc_auc": "0.8996753053157113",
          "cv_f1": "0.23423029700088208",
          "cv_balanced_accuracy": "0.8147552141146184",
          "cv_accuracy": "0.8210004319602585",
          "seconds": "0.52",
          "params": "{\"model__C\": 0.1}"
        },
        {
          "model": "decision_tree",
          "cv_average_precision": "0.4388281308432977",
          "cv_ap_std": "0.011265692748904568",
          "cv_roc_auc": "0.8389103461546666",
          "cv_f1": "0.44223392011095264",
          "cv_balanced_accuracy": "0.8633474410464844",
          "cv_accuracy": "0.9319997790973802",
          "seconds": "0.52",
          "params": "{\"model__max_depth\": 6}"
        },
        {
          "model": "dummy",
          "cv_average_precision": "0.03387498543177227",
          "cv_ap_std": "0.00017384793936397956",
          "cv_roc_auc": "0.5",
          "cv_f1": "0.0",
          "cv_balanced_accuracy": "0.5",
          "cv_accuracy": "0.9661250145682277",
          "seconds": "0.21",
          "params": "{}"
        }
      ],
      "importance": [
        {
          "feature": "torque",
          "importance_mean": "0.5336008929147458",
          "importance_std": "0.020561985208700083"
        },
        {
          "feature": "air_temperature",
          "importance_mean": "0.5028868551042733",
          "importance_std": "0.0061571699897666485"
        },
        {
          "feature": "rotational_speed",
          "importance_mean": "0.4222189045579338",
          "importance_std": "0.018202684297429376"
        },
        {
          "feature": "tool_wear",
          "importance_mean": "0.3162909587858203",
          "importance_std": "0.024393696456254756"
        },
        {
          "feature": "process_temperature",
          "importance_mean": "0.27833170435112686",
          "importance_std": "0.01487062397419446"
        },
        {
          "feature": "type",
          "importance_mean": "0.034751236130638685",
          "importance_std": "0.009324520996305383"
        }
      ],
      "schema": {
        "type": {
          "kind": "category",
          "nullable": true
        },
        "air_temperature": {
          "kind": "number",
          "nullable": true
        },
        "process_temperature": {
          "kind": "number",
          "nullable": true
        },
        "rotational_speed": {
          "kind": "number",
          "nullable": true
        },
        "torque": {
          "kind": "number",
          "nullable": true
        },
        "tool_wear": {
          "kind": "number",
          "nullable": true
        }
      }
    },
    {
      "summary": {
        "dataset": "credit",
        "selected_model": "hist_gradient",
        "criterion": "training CV average precision (non-dummy models)",
        "cv_average_precision": 0.5527975510649931,
        "folds": 3,
        "tuned": true,
        "dummy_cv_average_precision": 0.21574018466084613,
        "accuracy": 0.7735395189003437,
        "balanced_accuracy": 0.71018689606279,
        "precision": 0.48020434227330777,
        "recall": 0.5987261146496815,
        "f1": 0.5329553508150248,
        "roc_auc": 0.7753245421102285,
        "average_precision": 0.5458516335975065,
        "brier_score": 0.17720571086752676,
        "threshold": 0.5,
        "confusion_matrix": [
          [
            3750,
            814
          ],
          [
            504,
            752
          ]
        ],
        "test_rows": 5820,
        "positive_prevalence": 0.21580756013745706,
        "dummy_test_average_precision": 0.21580756013745706
      },
      "dataset": {
        "dataset": "credit",
        "uci_id": 350,
        "source": "https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients",
        "positive_class": "default",
        "source_rows": 30000,
        "downloaded_rows_used_before_cleaning": 30000,
        "clean_rows": 29098,
        "train_rows": 23278,
        "test_rows": 5820,
        "features": [
          "x1",
          "x6",
          "x7",
          "x8",
          "x9",
          "x10",
          "x11",
          "x12",
          "x13",
          "x14",
          "x15",
          "x16",
          "x17",
          "x18",
          "x19",
          "x20",
          "x21",
          "x22",
          "x23"
        ],
        "group_split": false,
        "phishing_cap": null,
        "seed": 42
      },
      "leaderboard": [
        {
          "model": "hist_gradient",
          "cv_average_precision": "0.5527975510649931",
          "cv_ap_std": "0.006415139779597588",
          "cv_roc_auc": "0.7811596928794643",
          "cv_f1": "0.5391957508113165",
          "cv_balanced_accuracy": "0.7156120790381374",
          "cv_accuracy": "0.7737777468489093",
          "seconds": "2.4",
          "params": "{\"model__max_leaf_nodes\": 15}"
        },
        {
          "model": "extra_trees",
          "cv_average_precision": "0.5418727937703852",
          "cv_ap_std": "0.00827751572741539",
          "cv_roc_auc": "0.7753797246149139",
          "cv_f1": "0.5399678109966869",
          "cv_balanced_accuracy": "0.708960859817345",
          "cv_accuracy": "0.7950426098679774",
          "seconds": "12.85",
          "params": "{\"model__max_depth\": 12}"
        },
        {
          "model": "random_forest",
          "cv_average_precision": "0.5405531996527131",
          "cv_ap_std": "0.011684595363198196",
          "cv_roc_auc": "0.7708452745847126",
          "cv_f1": "0.5308789849517566",
          "cv_balanced_accuracy": "0.6977945762832651",
          "cv_accuracy": "0.8074145189557056",
          "seconds": "38.76",
          "params": "{\"model__max_depth\": 12}"
        },
        {
          "model": "decision_tree",
          "cv_average_precision": "0.5085481887442019",
          "cv_ap_std": "0.010734017026654571",
          "cv_roc_auc": "0.7477457626077041",
          "cv_f1": "0.51359187313488",
          "cv_balanced_accuracy": "0.6979320200335847",
          "cv_accuracy": "0.7573669076903929",
          "seconds": "3.14",
          "params": "{\"model__max_depth\": 6}"
        },
        {
          "model": "logistic",
          "cv_average_precision": "0.5040149632356244",
          "cv_ap_std": "0.007201333907480491",
          "cv_roc_auc": "0.7311505001694557",
          "cv_f1": "0.4824998552275887",
          "cv_balanced_accuracy": "0.6810479563182099",
          "cv_accuracy": "0.7015635760976391",
          "seconds": "0.97",
          "params": "{\"model__C\": 0.1}"
        },
        {
          "model": "dummy",
          "cv_average_precision": "0.21574018466084613",
          "cv_ap_std": "1.3106348859321313e-05",
          "cv_roc_auc": "0.5",
          "cv_f1": "0.0",
          "cv_balanced_accuracy": "0.5",
          "cv_accuracy": "0.7842598153391539",
          "seconds": "0.34",
          "params": "{}"
        }
      ],
      "importance": [
        {
          "feature": "x6",
          "importance_mean": "0.18591918377086172",
          "importance_std": "0.011427098583519016"
        },
        {
          "feature": "x12",
          "importance_mean": "0.020923244435108956",
          "importance_std": "0.004918081402366919"
        },
        {
          "feature": "x1",
          "importance_mean": "0.01259368693083022",
          "importance_std": "0.005575060993524337"
        },
        {
          "feature": "x20",
          "importance_mean": "0.008833397904827104",
          "importance_std": "0.0009876329412571573"
        },
        {
          "feature": "x8",
          "importance_mean": "0.008087692239874525",
          "importance_std": "0.004093504386096457"
        },
        {
          "feature": "x7",
          "importance_mean": "0.0069296488449734905",
          "importance_std": "0.0006412543801354583"
        },
        {
          "feature": "x18",
          "importance_mean": "0.006825689009340811",
          "importance_std": "0.0017384377106204572"
        },
        {
          "feature": "x19",
          "importance_mean": "0.006090097750769408",
          "importance_std": "0.001408136874235036"
        },
        {
          "feature": "x10",
          "importance_mean": "0.004205270709130016",
          "importance_std": "0.00167336704228915"
        },
        {
          "feature": "x23",
          "importance_mean": "0.0027640552561638923",
          "importance_std": "0.0005606217084856775"
        },
        {
          "feature": "x13",
          "importance_mean": "0.0025724978432999737",
          "importance_std": "0.001429158913033808"
        },
        {
          "feature": "x21",
          "importance_mean": "0.002250786079807998",
          "importance_std": "0.0033015714025094226"
        },
        {
          "feature": "x17",
          "importance_mean": "0.0015437724400399662",
          "importance_std": "0.0025497316491215776"
        },
        {
          "feature": "x22",
          "importance_mean": "0.0011713458987579657",
          "importance_std": "0.001598693544212974"
        },
        {
          "feature": "x16",
          "importance_mean": "0.001062646657623419",
          "importance_std": "0.003196896808942093"
        },
        {
          "feature": "x9",
          "importance_mean": "0.0003077286488034255",
          "importance_std": "0.00042587083832320807"
        },
        {
          "feature": "x15",
          "importance_mean": "-0.0007944386062507617",
          "importance_std": "0.0034153515570955165"
        },
        {
          "feature": "x14",
          "importance_mean": "-0.0015848393170629544",
          "importance_std": "0.003677786871879011"
        },
        {
          "feature": "x11",
          "importance_mean": "-0.003332710408081585",
          "importance_std": "0.002965538377006049"
        }
      ],
      "schema": {
        "x1": {
          "kind": "number",
          "nullable": true
        },
        "x6": {
          "kind": "number",
          "nullable": true
        },
        "x7": {
          "kind": "number",
          "nullable": true
        },
        "x8": {
          "kind": "number",
          "nullable": true
        },
        "x9": {
          "kind": "number",
          "nullable": true
        },
        "x10": {
          "kind": "number",
          "nullable": true
        },
        "x11": {
          "kind": "number",
          "nullable": true
        },
        "x12": {
          "kind": "number",
          "nullable": true
        },
        "x13": {
          "kind": "number",
          "nullable": true
        },
        "x14": {
          "kind": "number",
          "nullable": true
        },
        "x15": {
          "kind": "number",
          "nullable": true
        },
        "x16": {
          "kind": "number",
          "nullable": true
        },
        "x17": {
          "kind": "number",
          "nullable": true
        },
        "x18": {
          "kind": "number",
          "nullable": true
        },
        "x19": {
          "kind": "number",
          "nullable": true
        },
        "x20": {
          "kind": "number",
          "nullable": true
        },
        "x21": {
          "kind": "number",
          "nullable": true
        },
        "x22": {
          "kind": "number",
          "nullable": true
        },
        "x23": {
          "kind": "number",
          "nullable": true
        }
      }
    }
  ],
  "environment": {
    "numpy": "2.2.6",
    "pandas": "2.2.3",
    "scikit-learn": "1.6.1",
    "joblib": "1.4.2",
    "tldextract": "5.3.0",
    "ucimlrepo": "0.0.7",
    "matplotlib": "3.10.1",
    "seaborn": "0.13.2",
    "python": "3.13.18 (main, Oct 26 2026, 15:28:15) [GCC 13.3.0]"
  }
};
