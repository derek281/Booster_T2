# Source atlas · Part 69

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_068.md) · [Next part](part_070.md)

<a id="f-83a6ee36b883dc"></a>

#### 10.744 Booster_T2/docs/section05/ai_api.txt

- Package and format — · text · mode depends on caller. 847 lines.
- Role ai api — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  
    2  ---------------- api.hpp ----------------
    3  #pragma once
    4  
    5  #include <string>
    6  
    7  #include <booster/third_party/nlohmann_json/json.hpp>
    8  
    9  namespace booster {
   10  namespace robot {
   11  
   12  /**
   13   * @file api.hpp
   14   * @brief Data types and RPC identifiers for AI chat and local voice services.
   15   *
   16   * This header defines request payloads for AiClient and LuiClient. Payload
   17   * objects can be serialized with ToJson() and populated with FromJson(). The AI
   18   * chat service provides conversational ASR, LLM, and TTS orchestration, while
   19   * the LUI service exposes standalone ASR and TTS control.
   20   *
   21   * @note The JSON conversion functions use nlohmann::json. Unless a function
   22   * explicitly wraps the error in std::runtime_error, malformed or incomplete
   23   * JSON may raise a nlohmann::json::exception.
   24   *
   25   * @par Model support
   26   * @note Supported model: K1 | T1 | T2
   27   * @note AI chat, direct speech, standalone ASR, and standalone TTS require
   28   * deployed AI/LUI, audio, and network services.
   29   * @note Face tracking supported model: K1 | T1
   30   * @note Face tracking requires an NVIDIA perception board. In the current RTC
   31   * service, standalone face-tracking RPC handlers acknowledge requests without
   32   * activating or stopping tracking.
   33   * @warning The face-tracking behavior described here reflects the RTC service
   34   * implementation shipped with this SDK revision. Re-verify the behavior after
   35   * upgrading the SDK, RTC service, or robot software.
   36   *
   37   * @see AiClient
   38   * @see LuiClient
   39   */
   40  
   41  /**
   42   * @brief Numeric identifiers for AI chat service operations.
   43   *
   44   * Applications normally call the corresponding convenience method on
   45   * AiClient. These identifiers are exposed for generic RPC access and protocol
   46   * diagnostics.
   47   */
   48  enum class AiApiId {
   49      kStartAiChat = 2000,      ///< Start an AI chat session; supported model: K1 | T1 | T2.
   50      kStopAiChat = 2001,       ///< Stop the active AI chat session; supported model: K1 | T1 | T2.
   51      kSpeak = 2002,            ///< Speak text during an active AI chat session; supported model: K1 | T1 | T2.
   52      kStartFaceTracking = 2003, ///< Acknowledged but currently has no tracking effect.
   53      kStopFaceTracking = 2004,  ///< Acknowledged but currently has no tracking effect.
   54  };
   55  
   56  /**
   57   * @brief Text-to-speech configuration for an AI chat session.
   58   *
   59   * The AI backend uses the voice identifier to choose a speaker and uses the
   60   * bracket-filter list to remove non-spoken annotations from generated text.
   61   *
   62   * @note Supported model: K1 | T1 | T2
   63   */
   64  class TtsConfig {
   65  public:
   66      /** @brief Constructs a configuration with an empty voice and filter list. */
   67      TtsConfig() = default;
   68  
   69      /**
   70       * @brief Constructs an AI chat TTS configuration.
   71       * @param voice_type Backend-defined TTS voice identifier.
   72       * @param ignore_bracket_text Bracket categories to remove before speech
   73       * synthesis. See ignore_bracket_text_ for supported values.
   74       */
   75      TtsConfig(const std::string &voice_type, const std::vector<int8_t> &ignore_bracket_text) :
   76          voice_type_(voice_type), ignore_bracket_text_(ignore_bracket_text) {
   77      }
   78  
   79  public:
   80      /**
   81       * @brief Populates this configuration from JSON.
   82       * @param json JSON object containing string field `voice_type` and integer
   83       * array field `ignore_bracket_text`.
   84       * @throws std::runtime_error If a required field is missing or has an
   85       * incompatible JSON type.
   86       */
   87      void FromJson(nlohmann::json &json) {
   88          try {
   89              voice_type_ = json.at("voice_type").get<std::string>();
   90  
   91              auto int_array = json.at("ignore_bracket_text").get<std::vector<int>>();
   92              ignore_bracket_text_.assign(int_array.begin(), int_array.end());
   93          } catch (const nlohmann::json::exception &e) {
   94              throw std::runtime_error("TtsConfig JSON error: " + std::string(e.what()));
   95          }
   96      }
   97  
   98      /**
   99       * @brief Serializes this configuration to JSON.
  100       * @return JSON object containing `voice_type` and `ignore_bracket_text`.
  101       */
  102      nlohmann::json ToJson() const {
  103          return {
  104              {"voice_type", voice_type_},
  105              {"ignore_bracket_text", std::vector<int>(ignore_bracket_text_.begin(), ignore_bracket_text_.end())}};
  106      }
  107  
  108  public:
  109      /**
  110       * Backend-defined voice identifier controlling language, speaker, and
  111       * timbre. Examples include `zh_male_wennuanahu_moon_bigtts` for Chinese and
  112       * American English, and `zh_female_shuangkuaisisi_emo_v2_mars_bigtts` for
  113       * Chinese and British English. Available identifiers are service-dependent.
  114       */
  115      std::string voice_type_;
  116  
  117      /**
  118       * Bracket categories whose enclosed text is removed before synthesis.
  119       * Supported values are 1 for full-width parentheses, 2 for ASCII
  120       * parentheses, 3 for full-width square brackets, 4 for ASCII square
  121       * brackets, and 5 for ASCII curly braces. The system prompt should place
  122       * non-spoken annotations inside the selected bracket categories.
  123       */
  124      std::vector<int8_t> ignore_bracket_text_;
  125  };
  126  
  127  /**
  128   * @brief Large-language-model persona and greeting configuration.
  129   * @note Supported model: K1 | T1 | T2
  130   */
  131  class LlmConfig {
  132  public:
  133      /** @brief Constructs a configuration with empty strings. */
  134      LlmConfig() = default;
  135  
  136      /**
  137       * @brief Constructs an LLM configuration.
  138       * @param system_prompt System instruction defining the assistant persona and
  139       * behavior.
  140       * @param welcome_msg Greeting supplied when the chat session starts.
  141       * @param prompt_name Backend-defined named persona or prompt preset. An
  142       * empty string selects no named preset.
  143       */
  144      LlmConfig(const std::string &system_prompt, const std::string &welcome_msg, const std::string &prompt_name = "") :
  145          system_prompt_(system_prompt), welcome_msg_(welcome_msg), prompt_name_(prompt_name) {
  146      }
  147  
  148      /**
  149       * @brief Populates this configuration from JSON.
  150       * @param json JSON object containing string fields `system_prompt`,
  151       * `welcome_msg`, and `prompt_name`.
  152       * @throws nlohmann::json::exception If a required field is missing or has
  153       * an incompatible type.
  154       */
  155      void FromJson(nlohmann::json &json) {
  156          system_prompt_ = json.at("system_prompt").get<std::string>();
  157          welcome_msg_ = json.at("welcome_msg").get<std::string>();
  158          prompt_name_ = json.at("prompt_name").get<std::string>();
  159      }
  160  
  161      /**
  162       * @brief Serializes this configuration to JSON.
  163       * @return JSON object containing the system prompt, greeting, and preset
  164       * name.
  165       */
  166      nlohmann::json ToJson() const {
  167          return {
  168              {"system_prompt", system_prompt_},
  169              {"welcome_msg", welcome_msg_},
  170              {"prompt_name", prompt_name_},
  171          };
  172      }
  173  
  174  public:
  175      std::string system_prompt_; ///< System instruction defining persona and behavior.
  176      std::string welcome_msg_;   ///< Greeting supplied when the session starts.
  177      std::string prompt_name_;   ///< Backend-defined named prompt or persona preset.
  178  };
  179  
  180  /**
  181   * @brief Speech-recognition interruption settings for an AI chat session.
  182   *
  183   * These settings apply when interruption mode is enabled and determine when
  184   * recognized user speech may interrupt robot speech.
  185   *
  186   * @note Supported model: K1 | T1 | T2
  187   */
  188  class AsrConfig {
  189  public:
  190      /**
  191       * @brief Constructs an empty configuration.
  192       * @warning interrupt_speech_duration_ is not initialized. Assign it before
  193       * serializing or sending the configuration.
  194       */
  195      AsrConfig() = default;
  196  
  197      /**
  198       * @brief Constructs ASR interruption settings.
  199       * @param interrupt_speech_duration Continuous speech duration threshold in
  200       * milliseconds for automatic interruption.
  201       * @param interrupt_keywords Keywords that immediately trigger interruption
  202       * when recognized.
  203       */
  204      AsrConfig(int32_t interrupt_speech_duration, std::vector<std::string> interrupt_keywords) :
  205          interrupt_speech_duration_(interrupt_speech_duration), interrupt_keywords_(interrupt_keywords) {
  206      }
  207  
  208      /**
  209       * @brief Populates this configuration from JSON.
  210       * @param json JSON object containing integer field
  211       * `interrupt_speech_duration` and string array field `interrupt_keywords`.
  212       * @throws nlohmann::json::exception If a required field is missing or has
  213       * an incompatible type.
  214       */
  215      void FromJson(nlohmann::json &json) {
  216          interrupt_speech_duration_ = json["interrupt_speech_duration"];
  217          interrupt_keywords_ = json["interrupt_keywords"];
  218      }
  219  
  220      /**
  221       * @brief Serializes this configuration to JSON.
  222       * @return JSON object containing the interruption duration and keywords.
  223       */
  224      nlohmann::json ToJson() const {
  225          return {{"interrupt_speech_duration", interrupt_speech_duration_},
  226                  {"interrupt_keywords", interrupt_keywords_}};
  227      }
  228  
  229  public:
  230      int32_t interrupt_speech_duration_; ///< Automatic interruption threshold in milliseconds.
  231      std::vector<std::string> interrupt_keywords_; ///< Interruption-triggering keywords.
  232  };
  233  
  234  /**
  235   * @brief Request payload for starting an AI chat session.
  236   *
  237   * The payload combines interruption behavior, conversational TTS, LLM persona,
  238   * ASR settings, and optional face-tracking intent.
  239   *
  240   * @note Supported model: K1 | T1 | T2
  241   * @note Face tracking supported model: K1 | T1
  242   * @note Face tracking requires an NVIDIA perception board. The current RTC
  243   * service does not activate tracking from this option.
  244   * @warning The face-tracking behavior is version-sensitive; re-verify it after
  245   * upgrading the SDK, RTC service, or robot software.
  246   */
  247  class StartAiChatParameter {
  248  public:
  249      /**
  250       * @brief Constructs an otherwise empty request with interruption disabled.
  251       * @warning asr_config_.interrupt_speech_duration_ and
  252       * enable_face_tracking_ are not initialized. Assign all request fields
  253       * before calling ToJson() or AiClient::StartAiChat().
  254       */
  255      StartAiChatParameter() = default;
  256  
  257  public:
  258      /**
  259       * @brief Populates this request from JSON.
  260       * @param json JSON object containing `interrupt_mode`,
  261       * `enable_face_tracking`, `tts_config`, `llm_config`, and `asr_config`.
  262       * @throws std::runtime_error If the nested TTS configuration is invalid.
  263       * @throws nlohmann::json::exception If another required field is missing or
  264       * has an incompatible type.
  265       */
  266      void FromJson(nlohmann::json &json) {
  267          interrupt_mode_ = json["interrupt_mode"];
  268          enable_face_tracking_ = json["enable_face_tracking"];
  269          tts_config_.FromJson(json["tts_config"]);
  270          llm_config_.FromJson(json["llm_config"]);
  271          asr_config_.FromJson(json["asr_config"]);
  272      }
  273  
  274      /**
  275       * @brief Serializes this request to the AI chat RPC representation.
  276       * @return JSON object containing all AI chat configuration sections.
  277       */
  278      nlohmann::json ToJson() const {
  279          nlohmann::json json;
  280          json["interrupt_mode"] = interrupt_mode_;
  281          json["asr_config"] = asr_config_.ToJson();
  282          json["llm_config"] = llm_config_.ToJson();
  283          json["tts_config"] = tts_config_.ToJson();
  284          json["enable_face_tracking"] = enable_face_tracking_;
  285          return json;
  286      }
  287  
  288  public:
  289      bool interrupt_mode_ = false; ///< Whether recognized user speech can interrupt robot speech.
  290      TtsConfig tts_config_;        ///< Conversational speech-synthesis settings.
  291      LlmConfig llm_config_;        ///< Persona, greeting, and named-prompt settings.
  292      AsrConfig asr_config_;        ///< Speech interruption thresholds and keywords.
  293      bool enable_face_tracking_;   ///< Face-tracking intent; see the model-support note above.
  294  };
  295  
  296  /**
  297   * @brief Request payload for speaking text through an active AI chat session.
  298   * @note Supported model: K1 | T1 | T2
  299   */
  300  class SpeakParameter {
  301  public:
  302      /** @brief Constructs a request with an empty message. */
  303      SpeakParameter() = default;
  304  
  305      /** @brief Constructs a speech request. @param msg Text to synthesize and play. */
  306      SpeakParameter(const std::string &msg) :
  307          msg_(msg) {
  308      }
  309  
  310  public:
  311      /**
  312       * @brief Populates this request from JSON.
  313       * @param json JSON object containing string field `msg`.
  314       * @throws nlohmann::json::exception If `msg` is missing or is not a string.
  315       */
  316      void FromJson(nlohmann::json &json) {
  317          msg_ = json["msg"];
  318      }
  319  
  320      /** @brief Serializes the message. @return JSON object containing `msg`. */
  321      nlohmann::json ToJson() const {
  322          nlohmann::json json;
  323          json["msg"] = msg_;
  324          return json;
  325      }
  326  
  327  public:
  328      std::string msg_; ///< Non-empty text to synthesize during an active AI chat session.
  329  };
  330  
  331  /**
  332   * @brief Numeric identifiers for standalone LUI speech operations.
  333   *
  334   * LUI provides speech recognition and synthesis independently of an AI chat
  335   * session. Applications normally call the corresponding LuiClient methods.
  336   */
  337  enum class LuiApiId {
  338      kStartAsr = 1000,    ///< Start microphone ASR; supported model: K1 | T1 | T2.
  339      kStopAsr = 1001,     ///< Stop standalone ASR; supported model: K1 | T1 | T2.
  340      kStartTts = 1050,    ///< Start a standalone TTS session; supported model: K1 | T1 | T2.
  341      kStopTts = 1051,     ///< Stop the standalone TTS session; supported model: K1 | T1 | T2.
  342      kSendTtsText = 1052, ///< Queue text for the active TTS session; supported model: K1 | T1 | T2.
  343  };
  344  
  345  /**
  346   * @brief Voice configuration for a standalone LUI TTS session.
  347   * @note Supported model: K1 | T1 | T2
  348   */
  349  class LuiTtsConfig {
  350  public:
  351      /** @brief Constructs a configuration with an empty voice identifier. */
  352      LuiTtsConfig() = default;
  353  
  354      /**
  355       * @brief Constructs a standalone TTS configuration.
  356       * @param voice_type Backend-defined TTS voice identifier.
  357       */
  358      LuiTtsConfig(const std::string &voice_type) :
  359          voice_type_(voice_type) {
  360      }
  361  
  362  public:
  363      /**
  364       * @brief Populates this configuration from JSON.
  365       * @param json JSON object containing string field `voice_type`.
  366       * @throws std::runtime_error If the field is missing or is not a string.
  367       */
  368      void FromJson(nlohmann::json &json) {
  369          try {
  370              voice_type_ = json.at("voice_type").get<std::string>();
  371          } catch (const nlohmann::json::exception &e) {
  372              throw std::runtime_error("LuiTtsConfig JSON error: " + std::string(e.what()));
  373          }
  374      }
  375  
  376      /** @brief Serializes the voice selection. @return JSON object containing `voice_type`. */
  377      nlohmann::json ToJson() const {
  378          return {
  379              {"voice_type", voice_type_}};
  380      }
  381  
  382  public:
  383      /**
  384       * Backend-defined voice identifier controlling language, speaker, and
  385       * timbre. Availability is determined by the deployed TTS service.
  386       */
  387      std::string voice_type_;
  388  };
  389  
  390  /**
  391   * @brief Text payload for a standalone LUI TTS session.
  392   * @note Supported model: K1 | T1 | T2
  393   */
  394  class LuiTtsParameter {
  395  public:
  396      /** @brief Constructs a payload with empty text. */
  397      LuiTtsParameter() = default;
  398  
  399      /** @brief Constructs a TTS text payload. @param text Non-empty text to synthesize. */
  400      LuiTtsParameter(const std::string &text) :
  401          text_(text) {
  402      }
  403  
  404  public:
  405      /**
  406       * @brief Populates this payload from JSON.
  407       * @param json JSON object containing string field `text`.
  408       * @throws std::runtime_error If the field is missing or is not a string.
  409       */
  410      void FromJson(nlohmann::json &json) {
  411          try {
  412              text_ = json.at("text").get<std::string>();
  413          } catch (const nlohmann::json::exception &e) {
  414              throw std::runtime_error("LuiTtsParameter JSON error: " + std::string(e.what()));
  415          }
  416      }
  417  
  418      /** @brief Serializes the TTS text. @return JSON object containing `text`. */
  419      nlohmann::json ToJson() const {
  420          return {
  421              {"text", text_}};
  422      }
  423  
  424  public:
  425      std::string text_; ///< Non-empty text to synthesize in the active LUI TTS session.
  426  };
  427  
  428  }
  429  } // namespace booster::robot
  430  
  431  ---------------- client.hpp ----------------
  432  #pragma once
  433  
  434  #include <memory>
  435  
  436  #include <booster/robot/rpc/rpc_client.hpp>
  437  
  438  #include "api.hpp"
  439  
  440  namespace booster {
  441  namespace robot {
  442  
  443  /**
  444   * @file client.hpp
  445   * @brief Synchronous RPC clients for AI chat and standalone voice services.
  446   *
  447   * AiClient controls conversational AI through `rt/AiApiTopic`. LuiClient
  448   * controls standalone ASR and TTS through `rt/LuiApiTopic`. Initialize a client
  449   * before sending requests. Both clients wait up to ten seconds for each RPC
  450   * response.
  451   *
  452   * @par Model support
  453   * @note Supported model: K1 | T1 | T2
  454   * @note AI chat, direct speech, standalone ASR, and standalone TTS require
  455   * their services and audio hardware.
  456   * @note Face tracking supported model: K1 | T1
  457   * @note Face tracking requires an NVIDIA perception board. The current RTC
  458   * service acknowledges standalone face-tracking requests but does not apply
  459   * them.
  460   * @warning The face-tracking behavior described here reflects the RTC service
  461   * implementation shipped with this SDK revision. Re-verify the behavior after
  462   * upgrading the SDK, RTC service, or robot software.
  463   *
  464   * @par Service dependencies
  465   * AI chat requires the RTC client, audio service, robot credentials, and
  466   * network access to the configured cloud service. LUI ASR/TTS requires the LUI
  467   * and audio services plus network access and valid service credentials.
  468   *
  469   * @see AiApiId
  470   * @see LuiApiId
  471   */
  472  
  473  /**
  474   * @brief Synchronous client for conversational AI operations.
  475   *
  476   * The client serializes typed request objects to JSON and sends them to the AI
  477   * RPC service. A successful start or stop response means that the service
  478   * accepted the asynchronous operation; it does not guarantee that cloud session
  479   * establishment or shutdown has already completed.
  480   */
  481  class AiClient {
  482  public:
  483      /** @brief Constructs an uninitialized AI client. */
  484      AiClient() = default;
  485  
  486      /** @brief Destroys the client and releases its RPC transport. */
  487      ~AiClient() = default;
  488  
  489      /**
  490       * @brief Initializes communication with the default robot.
  491       *
  492       * Requests are sent on `rt/AiApiTopic`. Calling Init() again replaces the
  493       * existing RPC transport.
  494       *
  495       * @note Supported model: K1 | T1 | T2
  496       */
  497      void Init();
  498  
  499      /**
  500       * @brief Initializes communication with a named robot.
  501       * @note Supported model: K1 | T1 | T2
  502       * @param robot_name Robot-name suffix appended to `rt/AiApiTopic/`. An empty
  503       * string selects the default topic.
  504       *
  505       */
  506      void Init(const std::string &robot_name);
  507  
  508      /**
  509       * @brief Sends an AI RPC request and returns only its status code.
  510       * @note Availability depends on the selected AiApiId. See api.hpp.
  511       *
  512       * This method waits synchronously for a response for up to ten seconds and
  513       * discards the response body.
  514       *
  515       * @param api_id AI operation identifier.
  516       * @param param Serialized JSON request body, or an empty string for
  517       * operations that take no payload.
  518       * @return `booster::robot::kRpcStatusCodeSuccess` (0) on success; otherwise
  519       * an RPC transport or AI service status code.
  520       *
  521       * @pre Init() or Init(const std::string &) has been called.
  522       */
  523      int32_t SendApiRequest(AiApiId api_id, const std::string &param);
  524  
  525      /**
  526       * @brief Sends an AI RPC request and returns the complete response.
  527       * @note Availability depends on the selected AiApiId. See api.hpp.
  528       *
  529       * This method waits synchronously for up to ten seconds. The response is
  530       * populated for successful and failed RPC responses.
  531       *
  532       * @param api_id AI operation identifier.
  533       * @param param Serialized JSON request body, or an empty string for
  534       * operations that take no payload.
  535       * @param[out] resp Complete response, including status header and body.
  536       * @return The status code stored in `resp`; zero indicates success.
  537       *
  538       * @pre Init() or Init(const std::string &) has been called.
  539       * @see booster::robot::Response
  540       */
  541      int32_t SendApiRequestWithResponse(AiApiId api_id, const std::string &param, Response &resp);
  542  
  543      /**
  544       * @brief Starts an AI chat session.
  545       * @note Supported model: K1 | T1 | T2
  546       * @note Face-tracking intent in `param` is hardware-dependent and is not
  547       * activated by the current RTC service implementation.
  548       * @warning This face-tracking behavior is version-sensitive; re-verify it
  549       * after upgrading the SDK, RTC service, or robot software.
  550       *
  551       * The service accepts the request and establishes the audio and cloud
  552       * session asynchronously. Starting while a session or start operation is
  553       * already active may return `kRpcStatusCodeConflict`.
  554       *
  555       * @param param Complete TTS, LLM, ASR, interruption, and face-tracking
  556       * configuration.
  557       * @return Zero when the start request is accepted; otherwise an RPC or AI
  558       * service status code.
  559       *
  560       * @pre The client is initialized and every uninitialized scalar in `param`
  561       * has been assigned.
  562       */
  563      int32_t StartAiChat(const StartAiChatParameter &param) {
  564          std::string body = param.ToJson().dump();
  565          return SendApiRequest(AiApiId::kStartAiChat, body);
  566      }
  567  
  568      /**
  569       * @brief Stops the active AI chat session.
  570       * @note Supported model: K1 | T1 | T2
  571       *
  572       * If a start is still in progress, the service queues the stop operation.
  573       * Stopping an already idle session is treated as success.
  574       *
  575       * @return Zero when the stop is accepted or the service is already idle;
  576       * otherwise an RPC or AI service status code.
  577       */
  578      int32_t StopAiChat() {
  579          return SendApiRequest(AiApiId::kStopAiChat, "");
  580      }
  581  
  582      /**
  583       * @brief Speaks text through the active AI chat session.
  584       * @note Supported model: K1 | T1 | T2
  585       *
  586       * @param param Non-empty text payload.
  587       * @return Zero on success. An empty message may return
  588       * `kRpcStatusCodeBadRequest`; calling without an active AI chat may return
  589       * `kRpcStatusCodeConflict`.
  590       *
  591       * @pre An AI chat session is active.
  592       */
  593      int32_t Speak(const SpeakParameter &param) {
  594          std::string body = param.ToJson().dump();
  595          return SendApiRequest(AiApiId::kSpeak, body);
  596      }
  597  
  598      /**
  599       * @brief Requests standalone face tracking to start.
  600       * @note Supported model: K1 | T1
  601       * @note Effective face tracking requires an NVIDIA perception board.
  602       *
  603       * @return The RPC status code. The current RTC service returns success but
  604       * does not activate tracking.
  605       *
  606       * @warning A zero return value from the current service is only an
  607       * acknowledgement and does not indicate that tracking started.
  608       * @warning This behavior is version-sensitive; re-verify it after upgrading
  609       * the SDK, RTC service, or robot software.
  610       */
  611      int32_t StartFaceTracking() {
  612          return SendApiRequest(AiApiId::kStartFaceTracking, "");
  613      }
  614  
  615      /**
  616       * @brief Requests standalone face tracking to stop.
  617       * @note Supported model: K1 | T1
  618       * @note Effective face tracking requires an NVIDIA perception board.
  619       *
  620       * @return The RPC status code. The current RTC service returns success but
  621       * does not change tracking state.
  622       *
  623       * @warning A zero return value from the current service is only an
  624       * acknowledgement and does not indicate that tracking stopped.
  625       * @warning This behavior is version-sensitive; re-verify it after upgrading
  626       * the SDK, RTC service, or robot software.
  627       */
  628      int32_t StopFaceTracking() {
  629          return SendApiRequest(AiApiId::kStopFaceTracking, "");
  630      }
  631  
  632  private:
  633      /** @brief Underlying synchronous DDS RPC transport, created by Init(). */
  634      std::shared_ptr<RpcClient> rpc_client_;
  635  };
  636  
  637  /**
  638   * @brief Synchronous client for standalone local-user-interface ASR and TTS.
  639   *
  640   * ASR captures robot microphone audio and publishes recognized text on
  641   * kTopicLuiAsrChunk. TTS must be started with a voice configuration before text
  642   * can be submitted for synthesis and playback.
  643   *
  644   * @note Supported model: K1 | T1 | T2
  645   * @note Requires deployed LUI and audio services plus valid network
  646   * credentials.
  647   */
  648  class LuiClient {
  649  public:
  650      /** @brief Constructs an uninitialized LUI client. */
  651      LuiClient() = default;
  652  
  653      /** @brief Destroys the client and releases its RPC transport. */
  654      ~LuiClient() = default;
  655  
  656      /**
  657       * @brief Initializes communication with the default robot.
  658       *
  659       * Requests are sent on `rt/LuiApiTopic`. Calling Init() again replaces the
  660       * existing RPC transport.
  661       *
  662       * @note Supported model: K1 | T1 | T2
  663       */
  664      void Init();
  665  
  666      /**
  667       * @brief Initializes communication with a named robot.
  668       * @note Supported model: K1 | T1 | T2
  669       * @param robot_name Robot-name suffix appended to `rt/LuiApiTopic/`. An
  670       * empty string selects the default topic.
  671       *
  672       */
  673      void Init(const std::string &robot_name);
  674  
  675      /**
  676       * @brief Sends a LUI RPC request and returns only its status code.
  677       * @note Supported model: K1 | T1 | T2
  678       * @note This applies to all current LuiApiId values.
  679       *
  680       * This method waits synchronously for a response for up to ten seconds and
  681       * discards the response body.
  682       *
  683       * @param api_id LUI operation identifier.
  684       * @param param Serialized JSON request body, or an empty string for
  685       * operations that take no payload.
  686       * @return Zero on success; otherwise an RPC transport or LUI service status
  687       * code.
  688       *
  689       * @pre Init() or Init(const std::string &) has been called.
  690       */
  691      int32_t SendApiRequest(LuiApiId api_id, const std::string &param);
  692  
  693      /**
  694       * @brief Sends a LUI RPC request and returns the complete response.
  695       * @note Supported model: K1 | T1 | T2
  696       * @note This applies to all current LuiApiId values.
  697       *
  698       * This method waits synchronously for up to ten seconds. The response is
  699       * populated for successful and failed RPC responses.
  700       *
  701       * @param api_id LUI operation identifier.
  702       * @param param Serialized JSON request body, or an empty string for
  703       * operations that take no payload.
  704       * @param[out] resp Complete response, including status header and body.
  705       * @return The status code stored in `resp`; zero indicates success.
  706       *
  707       * @pre Init() or Init(const std::string &) has been called.
  708       * @see booster::robot::Response
  709       */
  710      int32_t SendApiRequestWithResponse(LuiApiId api_id, const std::string &param, Response &resp);
  711  
  712      /**
  713       * @brief Starts standalone automatic speech recognition.
  714       * @note Supported model: K1 | T1 | T2
  715       * @note Requires a working microphone, audio service, network connection,
  716       * and valid cloud-service credentials.
  717       *
  718       * The service captures 16 kHz, mono, 16-bit PCM audio from the robot audio
  719       * service and publishes recognized text as booster_interface::msg::AsrChunk
  720       * messages on kTopicLuiAsrChunk.
  721       *
  722       * @return Zero when ASR starts successfully; otherwise an RPC or LUI service
  723       * status code.
  724       */
  725      int32_t StartAsr() {
  726          return SendApiRequest(LuiApiId::kStartAsr, "");
  727      }
  728  
  729      /**
  730       * @brief Stops standalone automatic speech recognition.
  731       * @note Supported model: K1 | T1 | T2
  732       *
  733       * @return Zero when ASR stops successfully; otherwise an RPC or LUI service
  734       * status code.
  735       */
  736      int32_t StopAsr() {
  737          return SendApiRequest(LuiApiId::kStopAsr, "");
  738      }
  739  
  740      /**
  741       * @brief Starts a standalone text-to-speech session.
  742       * @note Supported model: K1 | T1 | T2
  743       * @note Requires a working speaker, audio service, network connection, and
  744       * valid cloud-service credentials.
  745       *
  746       * The service initializes cloud synthesis and robot audio playback for the
  747       * selected voice. Call this method before SendTtsText().
  748       *
  749       * @param config Voice configuration for the new session.
  750       * @return Zero when TTS starts successfully; otherwise an RPC or LUI service
  751       * status code.
  752       */
  753      int32_t StartTts(const LuiTtsConfig &config) {
  754          std::string body = config.ToJson().dump();
  755          return SendApiRequest(LuiApiId::kStartTts, body);
  756      }
  757  
  758      /**
  759       * @brief Stops the active standalone TTS session.
  760       * @note Supported model: K1 | T1 | T2
  761       *
  762       * @return Zero when TTS stops successfully; otherwise an RPC or LUI service
  763       * status code.
  764       */
  765      int32_t StopTts() {
  766          return SendApiRequest(LuiApiId::kStopTts, "");
  767      }
  768  
  769      /**
  770       * @brief Sends text to the active standalone TTS session.
  771       * @note Supported model: K1 | T1 | T2
  772       *
  773       * The LUI service requires non-empty text and enforces at least one second
  774       * between accepted text requests. Requests sent too frequently may return
  775       * `kRpcStatusCodeRequestTooFrequent`.
  776       *
  777       * @param param Non-empty text to synthesize and play.
  778       * @return Zero when the text is accepted; otherwise an RPC or LUI service
  779       * status code.
  780       *
  781       * @pre StartTts() has completed successfully.
  782       */
  783      int32_t SendTtsText(const LuiTtsParameter &param) {
  784          std::string body = param.ToJson().dump();
  785          return SendApiRequest(LuiApiId::kSendTtsText, body);
  786      }
  787  
  788  private:
  789      /** @brief Underlying synchronous DDS RPC transport, created by Init(). */
  790      std::shared_ptr<RpcClient> rpc_client_;
  791  };
  792  
  793  }
  794  } // namespace booster::robot
  795  
  796  ---------------- const.hpp ----------------
  797  #pragma once
  798  
  799  #include <string>
  800  
  801  namespace booster {
  802  namespace robot {
  803  
  804  /**
  805   * @file const.hpp
  806   * @brief DDS topic names and identifiers shared by AI and LUI applications.
  807   *
  808   * These constants identify the subtitle and standalone ASR result streams
  809   * published by the robot services.
  810   *
  811   * @par Model support
  812   * @note Supported model: K1 | T1 | T2
  813   * @note Data is published only while the relevant AI or LUI service is
  814   * deployed, running, and producing results.
  815   */
  816  
  817  /**
  818   * @brief DDS channel carrying conversational AI subtitles.
  819   *
  820   * Messages use booster_interface::msg::Subtitle and include recognized human
  821   * speech and robot-generated text. Use kBoosterRobotUserId to distinguish robot
  822   * subtitle entries from human entries.
  823   *
  824   * @note Supported model: K1 | T1 | T2
  825   */
  826  static const std::string kTopicAiSubtitle = "rt/ai_subtitle";
  827  
  828  /**
  829   * @brief DDS channel carrying standalone LUI ASR result chunks.
  830   *
  831   * Messages use booster_interface::msg::AsrChunk and contain recognized text in
  832   * the message `text` field.
  833   *
  834   * @note Supported model: K1 | T1 | T2
  835   */
  836  static const std::string kTopicLuiAsrChunk = "rt/lui_asr_chunk";
  837  
  838  /**
  839   * @brief Fixed subtitle user identifier used for robot-generated speech.
  840   *
  841   * A booster_interface::msg::Subtitle whose `user_id` equals this value was
  842   * generated by the robot. Other identifiers represent human participants.
  843   */
  844  static const std::string kBoosterRobotUserId = "BoosterRobot";
  845  
  846  }
  847  } // namespace booster::robot
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2 | ---------------- api.hpp ---------------- | Statement / continuation | Contributes ---------------- api.hpp ---------------- to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | #include &lt;booster/third_party/nlohmann_json/json.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/third_party/nlohmann_json/json.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | * @file api.hpp | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | * @brief Data types and RPC identifiers for AI chat and local voice services. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | * This header defines request payloads for AiClient and LuiClient. Payload | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | * objects can be serialized with ToJson() and populated with FromJson(). The AI | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | * chat service provides conversational ASR, LLM, and TTS orchestration, while | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 19 | * the LUI service exposes standalone ASR and TTS control. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | * @note The JSON conversion functions use nlohmann::json. Unless a function | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | * explicitly wraps the error in std::runtime_error, malformed or incomplete | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | * JSON may raise a nlohmann::json::exception. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | * @par Model support | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | * @note AI chat, direct speech, standalone ASR, and standalone TTS require | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | * deployed AI/LUI, audio, and network services. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | * @note Face tracking supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | * @note Face tracking requires an NVIDIA perception board. In the current RTC | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | * service, standalone face-tracking RPC handlers acknowledge requests without | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | * activating or stopping tracking. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | * @warning The face-tracking behavior described here reflects the RTC service | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | * implementation shipped with this SDK revision. Re-verify the behavior after | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | * upgrading the SDK, RTC service, or robot software. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | * @see AiClient | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | * @see LuiClient | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | * @brief Numeric identifiers for AI chat service operations. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | * Applications normally call the corresponding convenience method on | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | * AiClient. These identifiers are exposed for generic RPC access and protocol | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | * diagnostics. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | enum class AiApiId { | Statement / continuation | Contributes enum class AiApiId { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | kStartAiChat = 2000,      ///&lt; Start an AI chat session; supported model: K1 \| T1 \| T2. | Configuration field | Sets kStartAiChat to 2000, ///&lt; Start an AI chat session; supported model: K1 \| T1 \| T2.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | kStopAiChat = 2001,       ///&lt; Stop the active AI chat session; supported model: K1 \| T1 \| T2. | Configuration field | Sets kStopAiChat to 2001, ///&lt; Stop the active AI chat session; supported model: K1 \| T1 \| T2.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | kSpeak = 2002,            ///&lt; Speak text during an active AI chat session; supported model: K1 \| T1 \| T2. | Configuration field | Sets kSpeak to 2002, ///&lt; Speak text during an active AI chat session; supported model: K1 \| T1 \| T2.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | kStartFaceTracking = 2003, ///&lt; Acknowledged but currently has no tracking effect. | Configuration field | Sets kStartFaceTracking to 2003, ///&lt; Acknowledged but currently has no tracking effect.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | kStopFaceTracking = 2004,  ///&lt; Acknowledged but currently has no tracking effect. | Configuration field | Sets kStopFaceTracking to 2004, ///&lt; Acknowledged but currently has no tracking effect.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 57 | * @brief Text-to-speech configuration for an AI chat session. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | * The AI backend uses the voice identifier to choose a speaker and uses the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | * bracket-filter list to remove non-spoken annotations from generated text. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 | class TtsConfig { | Statement / continuation | Contributes class TtsConfig { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | /** @brief Constructs a configuration with an empty voice and filter list. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 | TtsConfig() = default; | Statement / continuation | Contributes TtsConfig() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 70 | * @brief Constructs an AI chat TTS configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 71 | * @param voice_type Backend-defined TTS voice identifier. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | * @param ignore_bracket_text Bracket categories to remove before speech | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | * synthesis. See ignore_bracket_text_ for supported values. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | TtsConfig(const std::string &voice_type, const std::vector&lt;int8_t&gt; &ignore_bracket_text) : | Statement / continuation | Contributes TtsConfig(const std::string &voice_type, const std::vector&lt;int8_t&gt; &ignore_bracket_text) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | voice_type_(voice_type), ignore_bracket_text_(ignore_bracket_text) { | Statement / continuation | Contributes voice_type_(voice_type), ignore_bracket_text_(ignore_bracket_text) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | * @brief Populates this configuration from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | * @param json JSON object containing string field `voice_type` and integer | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 | * array field `ignore_bracket_text`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 84 | * @throws std::runtime_error If a required field is missing or has an | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | * incompatible JSON type. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 87 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | try { | Statement / continuation | Contributes try { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | voice_type_ = json.at("voice_type").get&lt;std::string&gt;(); | Configuration field | Sets voice_type_ to json.at("voice_type").get&lt;std::string&gt;();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | auto int_array = json.at("ignore_bracket_text").get&lt;std::vector&lt;int&gt;&gt;(); | Statement / continuation | Contributes auto int_array = json.at("ignore_bracket_text").get&lt;std::vector&lt;int&gt;&gt;(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | ignore_bracket_text_.assign(int_array.begin(), int_array.end()); | Statement / continuation | Contributes ignore_bracket_text_.assign(int_array.begin(), int_array.end()); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | } catch (const nlohmann::json::exception &e) { | Statement / continuation | Contributes } catch (const nlohmann::json::exception &e) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | throw std::runtime_error("TtsConfig JSON error: " + std::string(e.what())); | Statement / continuation | Contributes throw std::runtime_error("TtsConfig JSON error: " + std::string(e.what())); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 | * @brief Serializes this configuration to JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 100 | * @return JSON object containing `voice_type` and `ignore_bracket_text`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | return { | Statement / continuation | Contributes return { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | {"voice_type", voice_type_}, | Statement / continuation | Contributes {"voice_type", voice_type_}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | {"ignore_bracket_text", std::vector&lt;int&gt;(ignore_bracket_text_.begin(), ignore_bracket_text_.end())}}; | Statement / continuation | Contributes {"ignore_bracket_text", std::vector&lt;int&gt;(ignore_bracket_text_.begin(), ignore_bracket_text_.end())}}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 110 | * Backend-defined voice identifier controlling language, speaker, and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 111 | * timbre. Examples include `zh_male_wennuanahu_moon_bigtts` for Chinese and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 112 | * American English, and `zh_female_shuangkuaisisi_emo_v2_mars_bigtts` for | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 113 | * Chinese and British English. Available identifiers are service-dependent. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 114 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 115 | std::string voice_type_; | Configuration field | Sets std to :string voice_type_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | * Bracket categories whose enclosed text is removed before synthesis. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 119 | * Supported values are 1 for full-width parentheses, 2 for ASCII | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 120 | * parentheses, 3 for full-width square brackets, 4 for ASCII square | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 121 | * brackets, and 5 for ASCII curly braces. The system prompt should place | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 122 | * non-spoken annotations inside the selected bracket categories. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 123 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 124 | std::vector&lt;int8_t&gt; ignore_bracket_text_; | Configuration field | Sets std to :vector&lt;int8_t&gt; ignore_bracket_text_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 128 | * @brief Large-language-model persona and greeting configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 129 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 130 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 131 | class LlmConfig { | Statement / continuation | Contributes class LlmConfig { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | /** @brief Constructs a configuration with empty strings. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 134 | LlmConfig() = default; | Statement / continuation | Contributes LlmConfig() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 137 | * @brief Constructs an LLM configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 138 | * @param system_prompt System instruction defining the assistant persona and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 139 | * behavior. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 140 | * @param welcome_msg Greeting supplied when the chat session starts. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 141 | * @param prompt_name Backend-defined named persona or prompt preset. An | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | * empty string selects no named preset. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 143 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 144 | LlmConfig(const std::string &system_prompt, const std::string &welcome_msg, const std::string &prompt_name = "") : | Statement / continuation | Contributes LlmConfig(const std::string &system_prompt, const std::string &welcome_msg, const std::string &prompt_name = "") : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | system_prompt_(system_prompt), welcome_msg_(welcome_msg), prompt_name_(prompt_name) { | Statement / continuation | Contributes system_prompt_(system_prompt), welcome_msg_(welcome_msg), prompt_name_(prompt_name) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 149 | * @brief Populates this configuration from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 150 | * @param json JSON object containing string fields `system_prompt`, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 151 | * `welcome_msg`, and `prompt_name`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 152 | * @throws nlohmann::json::exception If a required field is missing or has | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 153 | * an incompatible type. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 154 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 155 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | system_prompt_ = json.at("system_prompt").get&lt;std::string&gt;(); | Configuration field | Sets system_prompt_ to json.at("system_prompt").get&lt;std::string&gt;();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | welcome_msg_ = json.at("welcome_msg").get&lt;std::string&gt;(); | Configuration field | Sets welcome_msg_ to json.at("welcome_msg").get&lt;std::string&gt;();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | prompt_name_ = json.at("prompt_name").get&lt;std::string&gt;(); | Configuration field | Sets prompt_name_ to json.at("prompt_name").get&lt;std::string&gt;();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 162 | * @brief Serializes this configuration to JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 163 | * @return JSON object containing the system prompt, greeting, and preset | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 164 | * name. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 165 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 166 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | return { | Statement / continuation | Contributes return { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | {"system_prompt", system_prompt_}, | Statement / continuation | Contributes {"system_prompt", system_prompt_}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | {"welcome_msg", welcome_msg_}, | Statement / continuation | Contributes {"welcome_msg", welcome_msg_}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | {"prompt_name", prompt_name_}, | Statement / continuation | Contributes {"prompt_name", prompt_name_}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | std::string system_prompt_; ///&lt; System instruction defining persona and behavior. | Configuration field | Sets std to :string system_prompt_; ///&lt; System instruction defining persona and behavior.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | std::string welcome_msg_;   ///&lt; Greeting supplied when the session starts. | Configuration field | Sets std to :string welcome_msg_; ///&lt; Greeting supplied when the session starts.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | std::string prompt_name_;   ///&lt; Backend-defined named prompt or persona preset. | Configuration field | Sets std to :string prompt_name_; ///&lt; Backend-defined named prompt or persona preset.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 181 | * @brief Speech-recognition interruption settings for an AI chat session. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 182 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | * These settings apply when interruption mode is enabled and determine when | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 184 | * recognized user speech may interrupt robot speech. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 185 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 187 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 188 | class AsrConfig { | Statement / continuation | Contributes class AsrConfig { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 191 | * @brief Constructs an empty configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 192 | * @warning interrupt_speech_duration_ is not initialized. Assign it before | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 193 | * serializing or sending the configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 194 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 195 | AsrConfig() = default; | Statement / continuation | Contributes AsrConfig() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 198 | * @brief Constructs ASR interruption settings. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 199 | * @param interrupt_speech_duration Continuous speech duration threshold in | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 200 | * milliseconds for automatic interruption. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 201 | * @param interrupt_keywords Keywords that immediately trigger interruption | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 202 | * when recognized. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 203 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 204 | AsrConfig(int32_t interrupt_speech_duration, std::vector&lt;std::string&gt; interrupt_keywords) : | Statement / continuation | Contributes AsrConfig(int32_t interrupt_speech_duration, std::vector&lt;std::string&gt; interrupt_keywords) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | interrupt_speech_duration_(interrupt_speech_duration), interrupt_keywords_(interrupt_keywords) { | Statement / continuation | Contributes interrupt_speech_duration_(interrupt_speech_duration), interrupt_keywords_(interrupt_keywords) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 209 | * @brief Populates this configuration from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 210 | * @param json JSON object containing integer field | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 211 | * `interrupt_speech_duration` and string array field `interrupt_keywords`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 212 | * @throws nlohmann::json::exception If a required field is missing or has | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 213 | * an incompatible type. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 214 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 215 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | interrupt_speech_duration_ = json["interrupt_speech_duration"]; | Configuration field | Sets interrupt_speech_duration_ to json["interrupt_speech_duration"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | interrupt_keywords_ = json["interrupt_keywords"]; | Configuration field | Sets interrupt_keywords_ to json["interrupt_keywords"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 221 | * @brief Serializes this configuration to JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 222 | * @return JSON object containing the interruption duration and keywords. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 223 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 224 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | return {{"interrupt_speech_duration", interrupt_speech_duration_}, | Statement / continuation | Contributes return {{"interrupt_speech_duration", interrupt_speech_duration_}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | {"interrupt_keywords", interrupt_keywords_}}; | Statement / continuation | Contributes {"interrupt_keywords", interrupt_keywords_}}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | int32_t interrupt_speech_duration_; ///&lt; Automatic interruption threshold in milliseconds. | Statement / continuation | Contributes int32_t interrupt_speech_duration_; ///&lt; Automatic interruption threshold in milliseconds. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | std::vector&lt;std::string&gt; interrupt_keywords_; ///&lt; Interruption-triggering keywords. | Configuration field | Sets std to :vector&lt;std::string&gt; interrupt_keywords_; ///&lt; Interruption-triggering keywords.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 235 | * @brief Request payload for starting an AI chat session. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 236 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | * The payload combines interruption behavior, conversational TTS, LLM persona, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 238 | * ASR settings, and optional face-tracking intent. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 239 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 241 | * @note Face tracking supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 242 | * @note Face tracking requires an NVIDIA perception board. The current RTC | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 243 | * service does not activate tracking from this option. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 244 | * @warning The face-tracking behavior is version-sensitive; re-verify it after | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 245 | * upgrading the SDK, RTC service, or robot software. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 246 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 247 | class StartAiChatParameter { | Statement / continuation | Contributes class StartAiChatParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 250 | * @brief Constructs an otherwise empty request with interruption disabled. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 251 | * @warning asr_config_.interrupt_speech_duration_ and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 252 | * enable_face_tracking_ are not initialized. Assign all request fields | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 253 | * before calling ToJson() or AiClient::StartAiChat(). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 254 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 255 | StartAiChatParameter() = default; | Statement / continuation | Contributes StartAiChatParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 259 | * @brief Populates this request from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 260 | * @param json JSON object containing `interrupt_mode`, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 261 | * `enable_face_tracking`, `tts_config`, `llm_config`, and `asr_config`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 262 | * @throws std::runtime_error If the nested TTS configuration is invalid. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 263 | * @throws nlohmann::json::exception If another required field is missing or | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 264 | * has an incompatible type. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 265 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 266 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 | interrupt_mode_ = json["interrupt_mode"]; | Configuration field | Sets interrupt_mode_ to json["interrupt_mode"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | enable_face_tracking_ = json["enable_face_tracking"]; | Configuration field | Sets enable_face_tracking_ to json["enable_face_tracking"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | tts_config_.FromJson(json["tts_config"]); | Statement / continuation | Contributes tts_config_.FromJson(json["tts_config"]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 | llm_config_.FromJson(json["llm_config"]); | Statement / continuation | Contributes llm_config_.FromJson(json["llm_config"]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 | asr_config_.FromJson(json["asr_config"]); | Statement / continuation | Contributes asr_config_.FromJson(json["asr_config"]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 275 | * @brief Serializes this request to the AI chat RPC representation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 276 | * @return JSON object containing all AI chat configuration sections. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 277 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 278 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | json["interrupt_mode"] = interrupt_mode_; | Statement / continuation | Contributes json["interrupt_mode"] = interrupt_mode_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | json["asr_config"] = asr_config_.ToJson(); | Statement / continuation | Contributes json["asr_config"] = asr_config_.ToJson(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | json["llm_config"] = llm_config_.ToJson(); | Statement / continuation | Contributes json["llm_config"] = llm_config_.ToJson(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 | json["tts_config"] = tts_config_.ToJson(); | Statement / continuation | Contributes json["tts_config"] = tts_config_.ToJson(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | json["enable_face_tracking"] = enable_face_tracking_; | Statement / continuation | Contributes json["enable_face_tracking"] = enable_face_tracking_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | bool interrupt_mode_ = false; ///&lt; Whether recognized user speech can interrupt robot speech. | Statement / continuation | Contributes bool interrupt_mode_ = false; ///&lt; Whether recognized user speech can interrupt robot speech. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | TtsConfig tts_config_;        ///&lt; Conversational speech-synthesis settings. | Statement / continuation | Contributes TtsConfig tts_config_; ///&lt; Conversational speech-synthesis settings. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | LlmConfig llm_config_;        ///&lt; Persona, greeting, and named-prompt settings. | Statement / continuation | Contributes LlmConfig llm_config_; ///&lt; Persona, greeting, and named-prompt settings. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 | AsrConfig asr_config_;        ///&lt; Speech interruption thresholds and keywords. | Statement / continuation | Contributes AsrConfig asr_config_; ///&lt; Speech interruption thresholds and keywords. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | bool enable_face_tracking_;   ///&lt; Face-tracking intent; see the model-support note above. | Statement / continuation | Contributes bool enable_face_tracking_; ///&lt; Face-tracking intent; see the model-support note above. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 295 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 296 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 297 | * @brief Request payload for speaking text through an active AI chat session. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 298 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 299 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 300 | class SpeakParameter { | Statement / continuation | Contributes class SpeakParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | /** @brief Constructs a request with an empty message. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 303 | SpeakParameter() = default; | Statement / continuation | Contributes SpeakParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 305 | /** @brief Constructs a speech request. @param msg Text to synthesize and play. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 306 | SpeakParameter(const std::string &msg) : | Statement / continuation | Contributes SpeakParameter(const std::string &msg) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 307 | msg_(msg) { | Statement / continuation | Contributes msg_(msg) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 308 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 312 | * @brief Populates this request from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 313 | * @param json JSON object containing string field `msg`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 314 | * @throws nlohmann::json::exception If `msg` is missing or is not a string. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 315 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 316 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 317 | msg_ = json["msg"]; | Configuration field | Sets msg_ to json["msg"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 | /** @brief Serializes the message. @return JSON object containing `msg`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 321 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | json["msg"] = msg_; | Statement / continuation | Contributes json["msg"] = msg_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | std::string msg_; ///&lt; Non-empty text to synthesize during an active AI chat session. | Configuration field | Sets std to :string msg_; ///&lt; Non-empty text to synthesize during an active AI chat session.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 332 | * @brief Numeric identifiers for standalone LUI speech operations. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 333 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 334 | * LUI provides speech recognition and synthesis independently of an AI chat | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 335 | * session. Applications normally call the corresponding LuiClient methods. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 336 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 337 | enum class LuiApiId { | Statement / continuation | Contributes enum class LuiApiId { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 338 | kStartAsr = 1000,    ///&lt; Start microphone ASR; supported model: K1 \| T1 \| T2. | Configuration field | Sets kStartAsr to 1000, ///&lt; Start microphone ASR; supported model: K1 \| T1 \| T2.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | kStopAsr = 1001,     ///&lt; Stop standalone ASR; supported model: K1 \| T1 \| T2. | Configuration field | Sets kStopAsr to 1001, ///&lt; Stop standalone ASR; supported model: K1 \| T1 \| T2.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 340 | kStartTts = 1050,    ///&lt; Start a standalone TTS session; supported model: K1 \| T1 \| T2. | Configuration field | Sets kStartTts to 1050, ///&lt; Start a standalone TTS session; supported model: K1 \| T1 \| T2.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 341 | kStopTts = 1051,     ///&lt; Stop the standalone TTS session; supported model: K1 \| T1 \| T2. | Configuration field | Sets kStopTts to 1051, ///&lt; Stop the standalone TTS session; supported model: K1 \| T1 \| T2.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | kSendTtsText = 1052, ///&lt; Queue text for the active TTS session; supported model: K1 \| T1 \| T2. | Configuration field | Sets kSendTtsText to 1052, ///&lt; Queue text for the active TTS session; supported model: K1 \| T1 \| T2.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 346 | * @brief Voice configuration for a standalone LUI TTS session. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 347 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 348 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 349 | class LuiTtsConfig { | Statement / continuation | Contributes class LuiTtsConfig { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 350 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 351 | /** @brief Constructs a configuration with an empty voice identifier. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 352 | LuiTtsConfig() = default; | Statement / continuation | Contributes LuiTtsConfig() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 354 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 355 | * @brief Constructs a standalone TTS configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 356 | * @param voice_type Backend-defined TTS voice identifier. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 357 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 358 | LuiTtsConfig(const std::string &voice_type) : | Statement / continuation | Contributes LuiTtsConfig(const std::string &voice_type) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 359 | voice_type_(voice_type) { | Statement / continuation | Contributes voice_type_(voice_type) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 360 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 361 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 362 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 364 | * @brief Populates this configuration from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 365 | * @param json JSON object containing string field `voice_type`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 366 | * @throws std::runtime_error If the field is missing or is not a string. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 367 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 368 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 369 | try { | Statement / continuation | Contributes try { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 370 | voice_type_ = json.at("voice_type").get&lt;std::string&gt;(); | Configuration field | Sets voice_type_ to json.at("voice_type").get&lt;std::string&gt;();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 371 | } catch (const nlohmann::json::exception &e) { | Statement / continuation | Contributes } catch (const nlohmann::json::exception &e) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 372 | throw std::runtime_error("LuiTtsConfig JSON error: " + std::string(e.what())); | Statement / continuation | Contributes throw std::runtime_error("LuiTtsConfig JSON error: " + std::string(e.what())); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 373 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 374 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 375 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 376 | /** @brief Serializes the voice selection. @return JSON object containing `voice_type`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 377 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | return { | Statement / continuation | Contributes return { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 379 | {"voice_type", voice_type_}}; | Statement / continuation | Contributes {"voice_type", voice_type_}}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 380 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 381 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 382 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 383 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 384 | * Backend-defined voice identifier controlling language, speaker, and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 385 | * timbre. Availability is determined by the deployed TTS service. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 386 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 387 | std::string voice_type_; | Configuration field | Sets std to :string voice_type_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 389 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 390 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 391 | * @brief Text payload for a standalone LUI TTS session. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 392 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 393 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 394 | class LuiTtsParameter { | Statement / continuation | Contributes class LuiTtsParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 395 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 396 | /** @brief Constructs a payload with empty text. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 397 | LuiTtsParameter() = default; | Statement / continuation | Contributes LuiTtsParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 398 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 399 | /** @brief Constructs a TTS text payload. @param text Non-empty text to synthesize. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 400 | LuiTtsParameter(const std::string &text) : | Statement / continuation | Contributes LuiTtsParameter(const std::string &text) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 401 | text_(text) { | Statement / continuation | Contributes text_(text) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 402 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 403 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 404 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 405 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 406 | * @brief Populates this payload from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 407 | * @param json JSON object containing string field `text`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 408 | * @throws std::runtime_error If the field is missing or is not a string. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 409 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 410 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 411 | try { | Statement / continuation | Contributes try { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 412 | text_ = json.at("text").get&lt;std::string&gt;(); | Configuration field | Sets text_ to json.at("text").get&lt;std::string&gt;();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 413 | } catch (const nlohmann::json::exception &e) { | Statement / continuation | Contributes } catch (const nlohmann::json::exception &e) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 414 | throw std::runtime_error("LuiTtsParameter JSON error: " + std::string(e.what())); | Statement / continuation | Contributes throw std::runtime_error("LuiTtsParameter JSON error: " + std::string(e.what())); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 415 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 416 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 417 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 418 | /** @brief Serializes the TTS text. @return JSON object containing `text`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 419 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 420 | return { | Statement / continuation | Contributes return { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 421 | {"text", text_}}; | Statement / continuation | Contributes {"text", text_}}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 422 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 423 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 424 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 425 | std::string text_; ///&lt; Non-empty text to synthesize in the active LUI TTS session. | Configuration field | Sets std to :string text_; ///&lt; Non-empty text to synthesize in the active LUI TTS session.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 426 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 427 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 428 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 429 | } // namespace booster::robot | Statement / continuation | Contributes } // namespace booster::robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 430 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 431 | ---------------- client.hpp ---------------- | Statement / continuation | Contributes ---------------- client.hpp ---------------- to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 432 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 433 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 434 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 435 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 436 | #include &lt;booster/robot/rpc/rpc_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/rpc/rpc_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 437 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 438 | #include "api.hpp" | Preprocessor directive | Applies #include "api.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 439 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 440 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 441 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 442 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 443 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 444 | * @file client.hpp | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 445 | * @brief Synchronous RPC clients for AI chat and standalone voice services. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 446 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 447 | * AiClient controls conversational AI through `rt/AiApiTopic`. LuiClient | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 448 | * controls standalone ASR and TTS through `rt/LuiApiTopic`. Initialize a client | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 449 | * before sending requests. Both clients wait up to ten seconds for each RPC | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 450 | * response. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 451 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 452 | * @par Model support | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 453 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 454 | * @note AI chat, direct speech, standalone ASR, and standalone TTS require | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 455 | * their services and audio hardware. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 456 | * @note Face tracking supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 457 | * @note Face tracking requires an NVIDIA perception board. The current RTC | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 458 | * service acknowledges standalone face-tracking requests but does not apply | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 459 | * them. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 460 | * @warning The face-tracking behavior described here reflects the RTC service | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 461 | * implementation shipped with this SDK revision. Re-verify the behavior after | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 462 | * upgrading the SDK, RTC service, or robot software. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 463 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 464 | * @par Service dependencies | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 465 | * AI chat requires the RTC client, audio service, robot credentials, and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 466 | * network access to the configured cloud service. LUI ASR/TTS requires the LUI | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 467 | * and audio services plus network access and valid service credentials. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 468 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 469 | * @see AiApiId | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 470 | * @see LuiApiId | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 471 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 472 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 473 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 474 | * @brief Synchronous client for conversational AI operations. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 475 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 476 | * The client serializes typed request objects to JSON and sends them to the AI | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 477 | * RPC service. A successful start or stop response means that the service | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 478 | * accepted the asynchronous operation; it does not guarantee that cloud session | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 479 | * establishment or shutdown has already completed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 480 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 481 | class AiClient { | Statement / continuation | Contributes class AiClient { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 482 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 483 | /** @brief Constructs an uninitialized AI client. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 484 | AiClient() = default; | Statement / continuation | Contributes AiClient() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 485 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 486 | /** @brief Destroys the client and releases its RPC transport. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 487 | ~AiClient() = default; | Statement / continuation | Contributes ~AiClient() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 488 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 489 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 490 | * @brief Initializes communication with the default robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 491 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 492 | * Requests are sent on `rt/AiApiTopic`. Calling Init() again replaces the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 493 | * existing RPC transport. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 494 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 495 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 496 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 497 | void Init(); | Statement / continuation | Contributes void Init(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 498 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 499 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 500 | * @brief Initializes communication with a named robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 501 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 502 | * @param robot_name Robot-name suffix appended to `rt/AiApiTopic/`. An empty | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 503 | * string selects the default topic. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 504 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 505 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 506 | void Init(const std::string &robot_name); | Statement / continuation | Contributes void Init(const std::string &robot_name); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 507 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 508 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 509 | * @brief Sends an AI RPC request and returns only its status code. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 510 | * @note Availability depends on the selected AiApiId. See api.hpp. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 511 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 512 | * This method waits synchronously for a response for up to ten seconds and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 513 | * discards the response body. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 514 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 515 | * @param api_id AI operation identifier. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 516 | * @param param Serialized JSON request body, or an empty string for | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 517 | * operations that take no payload. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 518 | * @return `booster::robot::kRpcStatusCodeSuccess` (0) on success; otherwise | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 519 | * an RPC transport or AI service status code. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 520 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 521 | * @pre Init() or Init(const std::string &) has been called. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 522 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 523 | int32_t SendApiRequest(AiApiId api_id, const std::string &param); | Statement / continuation | Contributes int32_t SendApiRequest(AiApiId api_id, const std::string &param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 524 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 525 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 526 | * @brief Sends an AI RPC request and returns the complete response. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 527 | * @note Availability depends on the selected AiApiId. See api.hpp. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 528 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 529 | * This method waits synchronously for up to ten seconds. The response is | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 530 | * populated for successful and failed RPC responses. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 531 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 532 | * @param api_id AI operation identifier. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 533 | * @param param Serialized JSON request body, or an empty string for | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 534 | * operations that take no payload. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 535 | * @param[out] resp Complete response, including status header and body. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 536 | * @return The status code stored in `resp`; zero indicates success. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 537 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 538 | * @pre Init() or Init(const std::string &) has been called. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 539 | * @see booster::robot::Response | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 540 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 541 | int32_t SendApiRequestWithResponse(AiApiId api_id, const std::string &param, Response &resp); | Statement / continuation | Contributes int32_t SendApiRequestWithResponse(AiApiId api_id, const std::string &param, Response &resp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 542 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 543 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 544 | * @brief Starts an AI chat session. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 545 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 546 | * @note Face-tracking intent in `param` is hardware-dependent and is not | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 547 | * activated by the current RTC service implementation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 548 | * @warning This face-tracking behavior is version-sensitive; re-verify it | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 549 | * after upgrading the SDK, RTC service, or robot software. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 550 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 551 | * The service accepts the request and establishes the audio and cloud | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 552 | * session asynchronously. Starting while a session or start operation is | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 553 | * already active may return `kRpcStatusCodeConflict`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 554 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 555 | * @param param Complete TTS, LLM, ASR, interruption, and face-tracking | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 556 | * configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 557 | * @return Zero when the start request is accepted; otherwise an RPC or AI | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 558 | * service status code. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 559 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 560 | * @pre The client is initialized and every uninitialized scalar in `param` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 561 | * has been assigned. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 562 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 563 | int32_t StartAiChat(const StartAiChatParameter &param) { | Statement / continuation | Contributes int32_t StartAiChat(const StartAiChatParameter &param) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 564 | std::string body = param.ToJson().dump(); | Configuration field | Sets std to :string body = param.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 565 | return SendApiRequest(AiApiId::kStartAiChat, body); | Statement / continuation | Contributes return SendApiRequest(AiApiId::kStartAiChat, body); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 566 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 567 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 568 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 569 | * @brief Stops the active AI chat session. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 570 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 571 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 572 | * If a start is still in progress, the service queues the stop operation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 573 | * Stopping an already idle session is treated as success. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 574 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 575 | * @return Zero when the stop is accepted or the service is already idle; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 576 | * otherwise an RPC or AI service status code. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 577 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 578 | int32_t StopAiChat() { | Statement / continuation | Contributes int32_t StopAiChat() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 579 | return SendApiRequest(AiApiId::kStopAiChat, ""); | Statement / continuation | Contributes return SendApiRequest(AiApiId::kStopAiChat, ""); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 580 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 581 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 582 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 583 | * @brief Speaks text through the active AI chat session. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 584 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 585 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 586 | * @param param Non-empty text payload. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 587 | * @return Zero on success. An empty message may return | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 588 | * `kRpcStatusCodeBadRequest`; calling without an active AI chat may return | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 589 | * `kRpcStatusCodeConflict`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 590 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 591 | * @pre An AI chat session is active. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 592 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 593 | int32_t Speak(const SpeakParameter &param) { | Statement / continuation | Contributes int32_t Speak(const SpeakParameter &param) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 594 | std::string body = param.ToJson().dump(); | Configuration field | Sets std to :string body = param.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 595 | return SendApiRequest(AiApiId::kSpeak, body); | Statement / continuation | Contributes return SendApiRequest(AiApiId::kSpeak, body); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 596 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 597 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 598 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 599 | * @brief Requests standalone face tracking to start. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 600 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 601 | * @note Effective face tracking requires an NVIDIA perception board. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 602 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 603 | * @return The RPC status code. The current RTC service returns success but | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 604 | * does not activate tracking. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 605 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 606 | * @warning A zero return value from the current service is only an | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 607 | * acknowledgement and does not indicate that tracking started. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 608 | * @warning This behavior is version-sensitive; re-verify it after upgrading | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 609 | * the SDK, RTC service, or robot software. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 610 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 611 | int32_t StartFaceTracking() { | Statement / continuation | Contributes int32_t StartFaceTracking() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 612 | return SendApiRequest(AiApiId::kStartFaceTracking, ""); | Statement / continuation | Contributes return SendApiRequest(AiApiId::kStartFaceTracking, ""); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 613 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 614 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 615 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 616 | * @brief Requests standalone face tracking to stop. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 617 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 618 | * @note Effective face tracking requires an NVIDIA perception board. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 619 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 620 | * @return The RPC status code. The current RTC service returns success but | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 621 | * does not change tracking state. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 622 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 623 | * @warning A zero return value from the current service is only an | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 624 | * acknowledgement and does not indicate that tracking stopped. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 625 | * @warning This behavior is version-sensitive; re-verify it after upgrading | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 626 | * the SDK, RTC service, or robot software. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 627 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 628 | int32_t StopFaceTracking() { | Statement / continuation | Contributes int32_t StopFaceTracking() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 629 | return SendApiRequest(AiApiId::kStopFaceTracking, ""); | Statement / continuation | Contributes return SendApiRequest(AiApiId::kStopFaceTracking, ""); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 630 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 631 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 632 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 633 | /** @brief Underlying synchronous DDS RPC transport, created by Init(). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 634 | std::shared_ptr&lt;RpcClient&gt; rpc_client_; | Configuration field | Sets std to :shared_ptr&lt;RpcClient&gt; rpc_client_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 635 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 636 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 637 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 638 | * @brief Synchronous client for standalone local-user-interface ASR and TTS. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 639 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 640 | * ASR captures robot microphone audio and publishes recognized text on | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 641 | * kTopicLuiAsrChunk. TTS must be started with a voice configuration before text | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 642 | * can be submitted for synthesis and playback. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 643 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 644 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 645 | * @note Requires deployed LUI and audio services plus valid network | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 646 | * credentials. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 647 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 648 | class LuiClient { | Statement / continuation | Contributes class LuiClient { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 649 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 650 | /** @brief Constructs an uninitialized LUI client. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 651 | LuiClient() = default; | Statement / continuation | Contributes LuiClient() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 652 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 653 | /** @brief Destroys the client and releases its RPC transport. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 654 | ~LuiClient() = default; | Statement / continuation | Contributes ~LuiClient() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 655 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 656 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 657 | * @brief Initializes communication with the default robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 658 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 659 | * Requests are sent on `rt/LuiApiTopic`. Calling Init() again replaces the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 660 | * existing RPC transport. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 661 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 662 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 663 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 664 | void Init(); | Statement / continuation | Contributes void Init(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 665 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 666 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 667 | * @brief Initializes communication with a named robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 668 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 669 | * @param robot_name Robot-name suffix appended to `rt/LuiApiTopic/`. An | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 670 | * empty string selects the default topic. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 671 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 672 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 673 | void Init(const std::string &robot_name); | Statement / continuation | Contributes void Init(const std::string &robot_name); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 674 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 675 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 676 | * @brief Sends a LUI RPC request and returns only its status code. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 677 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 678 | * @note This applies to all current LuiApiId values. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 679 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 680 | * This method waits synchronously for a response for up to ten seconds and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 681 | * discards the response body. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 682 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 683 | * @param api_id LUI operation identifier. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 684 | * @param param Serialized JSON request body, or an empty string for | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 685 | * operations that take no payload. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 686 | * @return Zero on success; otherwise an RPC transport or LUI service status | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 687 | * code. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 688 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 689 | * @pre Init() or Init(const std::string &) has been called. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 690 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 691 | int32_t SendApiRequest(LuiApiId api_id, const std::string &param); | Statement / continuation | Contributes int32_t SendApiRequest(LuiApiId api_id, const std::string &param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 692 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 693 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 694 | * @brief Sends a LUI RPC request and returns the complete response. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 695 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 696 | * @note This applies to all current LuiApiId values. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 697 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 698 | * This method waits synchronously for up to ten seconds. The response is | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 699 | * populated for successful and failed RPC responses. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 700 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 701 | * @param api_id LUI operation identifier. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 702 | * @param param Serialized JSON request body, or an empty string for | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 703 | * operations that take no payload. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 704 | * @param[out] resp Complete response, including status header and body. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 705 | * @return The status code stored in `resp`; zero indicates success. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 706 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 707 | * @pre Init() or Init(const std::string &) has been called. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 708 | * @see booster::robot::Response | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 709 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 710 | int32_t SendApiRequestWithResponse(LuiApiId api_id, const std::string &param, Response &resp); | Statement / continuation | Contributes int32_t SendApiRequestWithResponse(LuiApiId api_id, const std::string &param, Response &resp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 711 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 712 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 713 | * @brief Starts standalone automatic speech recognition. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 714 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 715 | * @note Requires a working microphone, audio service, network connection, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 716 | * and valid cloud-service credentials. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 717 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 718 | * The service captures 16 kHz, mono, 16-bit PCM audio from the robot audio | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 719 | * service and publishes recognized text as booster_interface::msg::AsrChunk | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 720 | * messages on kTopicLuiAsrChunk. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 721 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 722 | * @return Zero when ASR starts successfully; otherwise an RPC or LUI service | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 723 | * status code. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 724 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 725 | int32_t StartAsr() { | Statement / continuation | Contributes int32_t StartAsr() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 726 | return SendApiRequest(LuiApiId::kStartAsr, ""); | Statement / continuation | Contributes return SendApiRequest(LuiApiId::kStartAsr, ""); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 727 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 728 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 729 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 730 | * @brief Stops standalone automatic speech recognition. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 731 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 732 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 733 | * @return Zero when ASR stops successfully; otherwise an RPC or LUI service | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 734 | * status code. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 735 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 736 | int32_t StopAsr() { | Statement / continuation | Contributes int32_t StopAsr() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 737 | return SendApiRequest(LuiApiId::kStopAsr, ""); | Statement / continuation | Contributes return SendApiRequest(LuiApiId::kStopAsr, ""); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 738 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 739 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 740 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 741 | * @brief Starts a standalone text-to-speech session. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 742 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 743 | * @note Requires a working speaker, audio service, network connection, and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 744 | * valid cloud-service credentials. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 745 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 746 | * The service initializes cloud synthesis and robot audio playback for the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 747 | * selected voice. Call this method before SendTtsText(). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 748 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 749 | * @param config Voice configuration for the new session. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 750 | * @return Zero when TTS starts successfully; otherwise an RPC or LUI service | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 751 | * status code. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 752 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 753 | int32_t StartTts(const LuiTtsConfig &config) { | Statement / continuation | Contributes int32_t StartTts(const LuiTtsConfig &config) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 754 | std::string body = config.ToJson().dump(); | Configuration field | Sets std to :string body = config.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 755 | return SendApiRequest(LuiApiId::kStartTts, body); | Statement / continuation | Contributes return SendApiRequest(LuiApiId::kStartTts, body); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 756 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 757 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 758 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 759 | * @brief Stops the active standalone TTS session. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 760 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 761 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 762 | * @return Zero when TTS stops successfully; otherwise an RPC or LUI service | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 763 | * status code. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 764 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 765 | int32_t StopTts() { | Statement / continuation | Contributes int32_t StopTts() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 766 | return SendApiRequest(LuiApiId::kStopTts, ""); | Statement / continuation | Contributes return SendApiRequest(LuiApiId::kStopTts, ""); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 767 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 768 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 769 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 770 | * @brief Sends text to the active standalone TTS session. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 771 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 772 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 773 | * The LUI service requires non-empty text and enforces at least one second | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 774 | * between accepted text requests. Requests sent too frequently may return | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 775 | * `kRpcStatusCodeRequestTooFrequent`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 776 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 777 | * @param param Non-empty text to synthesize and play. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 778 | * @return Zero when the text is accepted; otherwise an RPC or LUI service | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 779 | * status code. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 780 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 781 | * @pre StartTts() has completed successfully. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 782 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 783 | int32_t SendTtsText(const LuiTtsParameter &param) { | Statement / continuation | Contributes int32_t SendTtsText(const LuiTtsParameter &param) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 784 | std::string body = param.ToJson().dump(); | Configuration field | Sets std to :string body = param.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 785 | return SendApiRequest(LuiApiId::kSendTtsText, body); | Statement / continuation | Contributes return SendApiRequest(LuiApiId::kSendTtsText, body); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 786 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 787 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 788 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 789 | /** @brief Underlying synchronous DDS RPC transport, created by Init(). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 790 | std::shared_ptr&lt;RpcClient&gt; rpc_client_; | Configuration field | Sets std to :shared_ptr&lt;RpcClient&gt; rpc_client_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 791 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 792 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 793 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 794 | } // namespace booster::robot | Statement / continuation | Contributes } // namespace booster::robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 795 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 796 | ---------------- const.hpp ---------------- | Statement / continuation | Contributes ---------------- const.hpp ---------------- to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 797 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 798 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 799 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 800 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 801 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 802 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 803 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 804 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 805 | * @file const.hpp | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 806 | * @brief DDS topic names and identifiers shared by AI and LUI applications. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 807 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 808 | * These constants identify the subtitle and standalone ASR result streams | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 809 | * published by the robot services. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 810 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 811 | * @par Model support | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 812 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 813 | * @note Data is published only while the relevant AI or LUI service is | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 814 | * deployed, running, and producing results. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 815 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 816 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 817 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 818 | * @brief DDS channel carrying conversational AI subtitles. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 819 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 820 | * Messages use booster_interface::msg::Subtitle and include recognized human | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 821 | * speech and robot-generated text. Use kBoosterRobotUserId to distinguish robot | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 822 | * subtitle entries from human entries. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 823 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 824 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 825 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 826 | static const std::string kTopicAiSubtitle = "rt/ai_subtitle"; | Statement / continuation | Contributes static const std::string kTopicAiSubtitle = "rt/ai_subtitle"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 827 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 828 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 829 | * @brief DDS channel carrying standalone LUI ASR result chunks. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 830 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 831 | * Messages use booster_interface::msg::AsrChunk and contain recognized text in | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 832 | * the message `text` field. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 833 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 834 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 835 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 836 | static const std::string kTopicLuiAsrChunk = "rt/lui_asr_chunk"; | Statement / continuation | Contributes static const std::string kTopicLuiAsrChunk = "rt/lui_asr_chunk"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 837 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 838 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 839 | * @brief Fixed subtitle user identifier used for robot-generated speech. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 840 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 841 | * A booster_interface::msg::Subtitle whose `user_id` equals this value was | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 842 | * generated by the robot. Other identifiers represent human participants. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 843 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 844 | static const std::string kBoosterRobotUserId = "BoosterRobot"; | Statement / continuation | Contributes static const std::string kBoosterRobotUserId = "BoosterRobot"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 845 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 846 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 847 | } // namespace booster::robot | Statement / continuation | Contributes } // namespace booster::robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-5cac041fe9a12c"></a>

#### 10.745 Booster_T2/docs/section05/arm_controller.txt

- Package and format — · text · mode depends on caller. 396 lines.
- Role arm controller — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  #ifndef __BOOSTER_ROBOTICS_SDK_ARM_CONTROLLER_HPP__
    2  #define __BOOSTER_ROBOTICS_SDK_ARM_CONTROLLER_HPP__
    3  
    4  #include <algorithm>
    5  #include <chrono>
    6  #include <cstdint>
    7  #include <iostream>
    8  #include <mutex>
    9  #include <string>
   10  #include <thread>
   11  #include <unordered_map>
   12  #include <vector>
   13  
   14  #include <booster/idl/b1/LowCmd.h>
   15  #include <booster/idl/b1/LowState.h>
   16  #include <booster/idl/b1/MotorCmd.h>
   17  #include <booster/robot/b1/b1_api_const.hpp>
   18  #include <booster/robot/b1/b1_loco_client.hpp>
   19  #include <booster/robot/channel/channel_factory.hpp>
   20  #include <booster/robot/channel/channel_publisher.hpp>
   21  #include <booster/robot/channel/channel_subscriber.hpp>
   22  #include <booster/robot/rpc/error.hpp>
   23  
   24  namespace booster {
   25  namespace robot {
   26  namespace b1 {
   27  
   28  /**
   29   * @file arm_controller.hpp
   30   * @brief Blocking low-level arm trajectory helper.
   31   * @note Supported model: K1 | T1
   32   */
   33  
   34  /**
   35   * @brief Four-degree-of-freedom arm aliases used by ArmController.
   36   *
   37   * The numeric values address the shared K1/T1 upper-body layout. They do not
   38   * match T2, whose right arm starts at index 9 and whose arms contain wrist
   39   * joints.
   40   *
   41   * @note Supported model: K1 | T1
   42   */
   43  enum class ArmJoint {
   44      kLeftPitch = 2,  ///< Left shoulder pitch, joint index 2.
   45      kLeftRoll = 3,   ///< Left shoulder roll, joint index 3.
   46      kLeftYaw = 4,    ///< Left arm joint index 4.
   47      kLeftElbow = 5,  ///< Left arm joint index 5.
   48      kRightPitch = 6, ///< Right shoulder pitch, joint index 6.
   49      kRightRoll = 7,  ///< Right shoulder roll, joint index 7.
   50      kRightYaw = 8,   ///< Right arm joint index 8.
   51      kRightElbow = 9, ///< Right arm joint index 9.
   52  };
   53  
   54  /**
   55   * @brief Queues and executes synchronized low-level arm position motions.
   56   *
   57   * Construction enables B1LocoClient::UpperBodyCustomControl() and subscribes
   58   * to kTopicLowState. ControlArm() only queues targets; Finish() interpolates
   59   * all queued joints together and publishes position commands at approximately
   60   * 100 Hz. The server applies configured joint-position limits.
   61   *
   62   * @note Supported model: K1 | T1
   63   * @note T2 uses the 7-DOF layout described by JointIndexWith7DofArm and is not
   64   * compatible with this controller.
   65   * @note This class is not thread-safe. Queue and execute motions from one
   66   * application thread.
   67   * @warning This is direct actuator control. Keep the robot supported, provide
   68   * adequate clearance, and use conservative target angles and durations.
   69   */
   70  class ArmController {
   71  public:
   72      /**
   73       * @brief Initializes transport, low-state tracking, and custom upper-body control.
   74       *
   75       * The constructor waits up to five seconds for low-state feedback, retries
   76       * enabling custom control up to five times, and logs failures. A low-state
   77       * timeout does not abort construction, so the application should not call
   78       * Finish() until valid feedback is available.
   79       *
   80       * @param ip Network interface name or address accepted by ChannelFactory;
   81       * an empty string selects the default interface.
   82       * @note Exceptions raised by channel initialization are propagated after
   83       * opened channels are closed.
   84       */
   85      explicit ArmController(const std::string &ip = "") :
   86          low_cmd_publisher_(kTopicJointCtrl) {
   87          try {
   88              ChannelFactory::Instance()->Init(0, ip);
   89              client_.Init();
   90  
   91              low_cmd_publisher_.InitChannel();
   92              tracker_.InitChannel();
   93              if (!WaitForTrackerReady(std::chrono::seconds(5))) {
   94                  std::cerr << "[WARN] LowState timeout." << std::endl;
   95              }
   96              std::this_thread::sleep_for(std::chrono::seconds(2));
   97  
   98              if (!RetryApiCall([this]() { return client_.UpperBodyCustomControl(true); },
   99                                "Enable UpperBodyCustomControl",
  100                                5,
  101                                std::chrono::seconds(1))) {
  102                  std::cerr << "[ERROR] Failed to enable UpperBodyCustomControl after retries."
  103                            << std::endl;
  104              }
  105              std::this_thread::sleep_for(std::chrono::milliseconds(500));
  106          } catch (...) {
  107              tracker_.CloseChannel();
  108              low_cmd_publisher_.CloseChannel();
  109              is_closed_ = true;
  110              throw;
  111          }
  112      }
  113  
  114      /** @brief Disables custom upper-body control and closes transport channels. */
  115      ~ArmController() {
  116          Close();
  117      }
  118  
  119      /** @brief ArmController instances cannot be copied. */
  120      ArmController(const ArmController &) = delete;
  121  
  122      /** @brief ArmController instances cannot be copy-assigned. */
  123      ArmController &operator=(const ArmController &) = delete;
  124  
  125      /** @brief ArmController instances cannot be moved. */
  126      ArmController(ArmController &&) = delete;
  127  
  128      /** @brief ArmController instances cannot be move-assigned. */
  129      ArmController &operator=(ArmController &&) = delete;
  130  
  131      /**
  132       * @brief Queues a target for one named arm joint.
  133       * @param joint_idx K1/T1 arm joint to control.
  134       * @param target_rad Target joint position in radians.
  135       * @param duration_ms Motion duration in milliseconds. Values below 50 ms
  136       * are raised to 50 ms.
  137       * @return This controller, enabling chained ControlArm() calls.
  138       * @note The command is not transmitted until Finish() is called.
  139       */
  140      ArmController &ControlArm(ArmJoint joint_idx,
  141                                float target_rad,
  142                                float duration_ms) {
  143          return ControlArm(static_cast<int>(joint_idx), target_rad, duration_ms);
  144      }
  145  
  146      /**
  147       * @brief Queues a target using a raw K1/T1 joint index.
  148       * @param joint_idx Joint index in the inclusive range 2 through 9.
  149       * @param target_rad Target joint position in radians.
  150       * @param duration_ms Motion duration in milliseconds. Values below 50 ms
  151       * are raised to 50 ms.
  152       * @return This controller, enabling chained ControlArm() calls.
  153       * @note An index outside 2 through 9 is silently ignored.
  154       */
  155      ArmController &ControlArm(int joint_idx,
  156                                float target_rad,
  157                                float duration_ms) {
  158          if (joint_idx < kArmJointStart || joint_idx > kArmJointEnd) {
  159              return *this;
  160          }
  161  
  162          duration_ms = std::max(50.0f, duration_ms);
  163          pending_actions_[joint_idx] = PendingAction{
  164              target_rad,
  165              duration_ms / 1000.0f,
  166          };
  167          return *this;
  168      }
  169  
  170      /**
  171       * @brief Executes all queued arm targets as synchronized linear motions.
  172       *
  173       * Each joint uses its own requested duration. Shorter motions hold their
  174       * final position while longer motions complete. Pending actions are cleared
  175       * before the method returns.
  176       *
  177       * @return `true` when no targets were queued or every low-level publish
  178       * succeeded; `false` if any publish failed.
  179       * @warning This method is blocking for the longest queued duration.
  180       */
  181      bool Finish() {
  182          if (pending_actions_.empty()) {
  183              return true;
  184          }
  185  
  186          std::unordered_map<int, PlannedTask> tasks;
  187          float max_duration = 0.0f;
  188          for (const auto &action : pending_actions_) {
  189              const float duration = action.second.duration_seconds;
  190              max_duration = std::max(max_duration, duration);
  191              tasks[action.first] = PlannedTask{
  192                  tracker_.GetJointQ(action.first),
  193                  action.second.target_rad,
  194                  duration,
  195              };
  196          }
  197  
  198          bool success = true;
  199          const auto start_time = std::chrono::steady_clock::now();
  200  
  201          while (true) {
  202              const float elapsed = std::chrono::duration<float>(
  203                                        std::chrono::steady_clock::now() - start_time)
  204                                        .count();
  205              if (elapsed > max_duration + 0.02f) {
  206                  break;
  207              }
  208  
  209              booster_interface::msg::LowCmd cmd_msg;
  210              std::vector<booster_interface::msg::MotorCmd> cmd_list(
  211                  kLowLevelJointCount);
  212              const std::vector<float> current_real_q = tracker_.GetAllQ();
  213  
  214              for (std::size_t i = 0; i < kLowLevelJointCount; ++i) {
  215                  booster_interface::msg::MotorCmd motor;
  216                  motor.mode(0x0A);
  217                  motor.dq(0.0f);
  218                  motor.tau(0.0f);
  219  
  220                  auto task_it = tasks.find(static_cast<int>(i));
  221                  if (task_it != tasks.end()) {
  222                      const PlannedTask &task = task_it->second;
  223                      const float progress = std::min(1.0f, elapsed / task.duration_seconds);
  224                      const float target_q =
  225                          task.start_q + (task.end_q - task.start_q) * progress;
  226                      motor.q(target_q);
  227                      motor.kp(60.0f);
  228                      motor.kd(3.0f);
  229                  } else if (i >= static_cast<std::size_t>(kArmJointStart) && i <= static_cast<std::size_t>(kArmJointEnd)) {
  230                      motor.q(current_real_q.at(i));
  231                      motor.kp(60.0f);
  232                      motor.kd(3.0f);
  233                  } else {
  234                      motor.q(0.0f);
  235                      motor.kp(0.0f);
  236                      motor.kd(0.0f);
  237                  }
  238  
  239                  cmd_list[i] = std::move(motor);
  240              }
  241  
  242              cmd_msg.motor_cmd(std::move(cmd_list));
  243              success = low_cmd_publisher_.Write(&cmd_msg) && success;
  244              std::this_thread::sleep_for(std::chrono::milliseconds(10));
  245          }
  246  
  247          pending_actions_.clear();
  248          return success;
  249      }
  250  
  251      /**
  252       * @brief Disables upper-body custom control and releases all channels.
  253       *
  254       * This method is idempotent. It discards queued targets. A failure to
  255       * disable the robot action is logged and channel cleanup still proceeds.
  256       */
  257      void Close() {
  258          if (is_closed_) {
  259              return;
  260          }
  261  
  262          if (!RetryApiCall([this]() { return client_.UpperBodyCustomControl(false); },
  263                            "Disable UpperBodyCustomControl",
  264                            3,
  265                            std::chrono::seconds(1))) {
  266              std::cerr << "[WARN] Failed to disable UpperBodyCustomControl."
  267                        << std::endl;
  268          }
  269  
  270          tracker_.CloseChannel();
  271          low_cmd_publisher_.CloseChannel();
  272          pending_actions_.clear();
  273          is_closed_ = true;
  274      }
  275  
  276  private:
  277      class LowStateTracker {
  278      public:
  279          LowStateTracker() :
  280              joint_positions_(kLowLevelJointCount, 0.0f),
  281              channel_subscriber_(
  282                  kTopicLowState,
  283                  [this](const void *msg) { HandleMessage(msg); }) {
  284          }
  285  
  286          void InitChannel() {
  287              channel_subscriber_.InitChannel();
  288          }
  289  
  290          void CloseChannel() {
  291              channel_subscriber_.CloseChannel();
  292          }
  293  
  294          bool Ready() const {
  295              std::lock_guard<std::mutex> lock(mutex_);
  296              return ready_;
  297          }
  298  
  299          float GetJointQ(int joint_idx) const {
  300              std::lock_guard<std::mutex> lock(mutex_);
  301              if (joint_idx < 0 || joint_idx >= static_cast<int>(joint_positions_.size())) {
  302                  return 0.0f;
  303              }
  304              return joint_positions_[joint_idx];
  305          }
  306  
  307          std::vector<float> GetAllQ() const {
  308              std::lock_guard<std::mutex> lock(mutex_);
  309              return joint_positions_;
  310          }
  311  
  312      private:
  313          void HandleMessage(const void *msg) {
  314              const auto *low_state =
  315                  static_cast<const booster_interface::msg::LowState *>(msg);
  316              std::lock_guard<std::mutex> lock(mutex_);
  317              const auto &motor_states = low_state->motor_state_parallel();
  318              const std::size_t count = std::min(motor_states.size(), joint_positions_.size());
  319              for (std::size_t i = 0; i < count; ++i) {
  320                  joint_positions_[i] = motor_states[i].q();
  321              }
  322              ready_ = true;
  323          }
  324  
  325      private:
  326          mutable std::mutex mutex_;
  327          bool ready_{false};
  328          std::vector<float> joint_positions_;
  329          ChannelSubscriber<booster_interface::msg::LowState> channel_subscriber_;
  330      };
  331  
  332      struct PendingAction {
  333          float target_rad;
  334          float duration_seconds;
  335      };
  336  
  337      struct PlannedTask {
  338          float start_q;
  339          float end_q;
  340          float duration_seconds;
  341      };
  342  
  343  private:
  344      template <typename Func>
  345      bool RetryApiCall(Func &&func,
  346                        const std::string &description,
  347                        int max_retries,
  348                        std::chrono::milliseconds delay) {
  349          for (int attempt = 0; attempt < max_retries; ++attempt) {
  350              const int32_t ret = func();
  351              if (ret == kRpcStatusCodeSuccess) {
  352                  return true;
  353              }
  354              if (ret == kRpcStatusCodeTimeout) {
  355                  std::cerr << "[WARN] '" << description
  356                            << "' failed (RPC Timeout 100). Retrying "
  357                            << (attempt + 1) << "/" << max_retries << "..."
  358                            << std::endl;
  359                  std::this_thread::sleep_for(delay);
  360                  continue;
  361              }
  362              std::cerr << "[ERROR] '" << description
  363                        << "' failed, code = " << ret << std::endl;
  364              return false;
  365          }
  366          return false;
  367      }
  368  
  369      bool WaitForTrackerReady(std::chrono::milliseconds timeout) {
  370          const auto start = std::chrono::steady_clock::now();
  371          while (!tracker_.Ready()) {
  372              if (std::chrono::steady_clock::now() - start > timeout) {
  373                  return false;
  374              }
  375              std::this_thread::sleep_for(std::chrono::milliseconds(10));
  376          }
  377          return true;
  378      }
  379  
  380  private:
  381      static constexpr int kArmJointStart = 2;
  382      static constexpr int kArmJointEnd = 9;
  383      static constexpr std::size_t kLowLevelJointCount = kJointCnt;
  384  
  385      B1LocoClient client_;
  386      ChannelPublisher<booster_interface::msg::LowCmd> low_cmd_publisher_;
  387      LowStateTracker tracker_;
  388      std::unordered_map<int, PendingAction> pending_actions_;
  389      bool is_closed_{false};
  390  };
  391  
  392  }
  393  }
  394  } // namespace booster::robot::b1
  395  
  396  #endif // __BOOSTER_ROBOTICS_SDK_ARM_CONTROLLER_HPP__
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #ifndef __BOOSTER_ROBOTICS_SDK_ARM_CONTROLLER_HPP__ | Preprocessor directive | Applies #ifndef __BOOSTER_ROBOTICS_SDK_ARM_CONTROLLER_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #define __BOOSTER_ROBOTICS_SDK_ARM_CONTROLLER_HPP__ | Preprocessor directive | Applies #define __BOOSTER_ROBOTICS_SDK_ARM_CONTROLLER_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include &lt;algorithm&gt; | Preprocessor directive | Applies #include &lt;algorithm&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;chrono&gt; | Preprocessor directive | Applies #include &lt;chrono&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 | #include &lt;thread&gt; | Preprocessor directive | Applies #include &lt;thread&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 11 | #include &lt;unordered_map&gt; | Preprocessor directive | Applies #include &lt;unordered_map&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 12 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | #include &lt;booster/idl/b1/LowCmd.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/b1/LowCmd.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 15 | #include &lt;booster/idl/b1/LowState.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/b1/LowState.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 16 | #include &lt;booster/idl/b1/MotorCmd.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/b1/MotorCmd.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 17 | #include &lt;booster/robot/b1/b1_api_const.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_api_const.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 18 | #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 19 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 20 | #include &lt;booster/robot/channel/channel_publisher.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_publisher.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 21 | #include &lt;booster/robot/channel/channel_subscriber.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_subscriber.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 22 | #include &lt;booster/robot/rpc/error.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/rpc/error.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | namespace b1 { | Statement / continuation | Contributes namespace b1 { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | * @file arm_controller.hpp | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | * @brief Blocking low-level arm trajectory helper. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | * @brief Four-degree-of-freedom arm aliases used by ArmController. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | * The numeric values address the shared K1/T1 upper-body layout. They do not | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | * match T2, whose right arm starts at index 9 and whose arms contain wrist | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | * joints. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | enum class ArmJoint { | Statement / continuation | Contributes enum class ArmJoint { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | kLeftPitch = 2,  ///&lt; Left shoulder pitch, joint index 2. | Configuration field | Sets kLeftPitch to 2, ///&lt; Left shoulder pitch, joint index 2.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | kLeftRoll = 3,   ///&lt; Left shoulder roll, joint index 3. | Configuration field | Sets kLeftRoll to 3, ///&lt; Left shoulder roll, joint index 3.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | kLeftYaw = 4,    ///&lt; Left arm joint index 4. | Configuration field | Sets kLeftYaw to 4, ///&lt; Left arm joint index 4.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | kLeftElbow = 5,  ///&lt; Left arm joint index 5. | Configuration field | Sets kLeftElbow to 5, ///&lt; Left arm joint index 5.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | kRightPitch = 6, ///&lt; Right shoulder pitch, joint index 6. | Configuration field | Sets kRightPitch to 6, ///&lt; Right shoulder pitch, joint index 6.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | kRightRoll = 7,  ///&lt; Right shoulder roll, joint index 7. | Configuration field | Sets kRightRoll to 7, ///&lt; Right shoulder roll, joint index 7.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | kRightYaw = 8,   ///&lt; Right arm joint index 8. | Configuration field | Sets kRightYaw to 8, ///&lt; Right arm joint index 8.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | kRightElbow = 9, ///&lt; Right arm joint index 9. | Configuration field | Sets kRightElbow to 9, ///&lt; Right arm joint index 9.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 55 | * @brief Queues and executes synchronized low-level arm position motions. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | * Construction enables B1LocoClient::UpperBodyCustomControl() and subscribes | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | * to kTopicLowState. ControlArm() only queues targets; Finish() interpolates | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | * all queued joints together and publishes position commands at approximately | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | * 100 Hz. The server applies configured joint-position limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | * @note T2 uses the 7-DOF layout described by JointIndexWith7DofArm and is not | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 | * compatible with this controller. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | * @note This class is not thread-safe. Queue and execute motions from one | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | * application thread. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 | * @warning This is direct actuator control. Keep the robot supported, provide | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | * adequate clearance, and use conservative target angles and durations. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 70 | class ArmController { | Statement / continuation | Contributes class ArmController { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | * @brief Initializes transport, low-state tracking, and custom upper-body control. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | * The constructor waits up to five seconds for low-state feedback, retries | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | * enabling custom control up to five times, and logs failures. A low-state | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | * timeout does not abort construction, so the application should not call | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | * Finish() until valid feedback is available. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 79 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | * @param ip Network interface name or address accepted by ChannelFactory; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | * an empty string selects the default interface. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | * @note Exceptions raised by channel initialization are propagated after | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 | * opened channels are closed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 84 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | explicit ArmController(const std::string &ip = "") : | Statement / continuation | Contributes explicit ArmController(const std::string &ip = "") : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | low_cmd_publisher_(kTopicJointCtrl) { | Statement / continuation | Contributes low_cmd_publisher_(kTopicJointCtrl) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | try { | Statement / continuation | Contributes try { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | ChannelFactory::Instance()-&gt;Init(0, ip); | Configuration field | Sets ChannelFactory to :Instance()-&gt;Init(0, ip);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | client_.Init(); | Statement / continuation | Contributes client_.Init(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | low_cmd_publisher_.InitChannel(); | Statement / continuation | Contributes low_cmd_publisher_.InitChannel(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | tracker_.InitChannel(); | Statement / continuation | Contributes tracker_.InitChannel(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | if (!WaitForTrackerReady(std::chrono::seconds(5))) { | Statement / continuation | Contributes if (!WaitForTrackerReady(std::chrono::seconds(5))) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | std::cerr &lt;&lt; "[WARN] LowState timeout." &lt;&lt; std::endl; | Configuration field | Sets std to :cerr &lt;&lt; "[WARN] LowState timeout." &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | std::this_thread::sleep_for(std::chrono::seconds(2)); | Configuration field | Sets std to :this_thread::sleep_for(std::chrono::seconds(2));. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | if (!RetryApiCall([this]() { return client_.UpperBodyCustomControl(true); }, | Statement / continuation | Contributes if (!RetryApiCall([this]() { return client_.UpperBodyCustomControl(true); }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | "Enable UpperBodyCustomControl", | Statement / continuation | Contributes "Enable UpperBodyCustomControl", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | 5, | Statement / continuation | Contributes 5, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | std::chrono::seconds(1))) { | Configuration field | Sets std to :chrono::seconds(1))) {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | std::cerr &lt;&lt; "[ERROR] Failed to enable UpperBodyCustomControl after retries." | Configuration field | Sets std to :cerr &lt;&lt; "[ERROR] Failed to enable UpperBodyCustomControl after retries.". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | &lt;&lt; std::endl; | Statement / continuation | Contributes &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | std::this_thread::sleep_for(std::chrono::milliseconds(500)); | Configuration field | Sets std to :this_thread::sleep_for(std::chrono::milliseconds(500));. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | } catch (...) { | Statement / continuation | Contributes } catch (...) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | tracker_.CloseChannel(); | Statement / continuation | Contributes tracker_.CloseChannel(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | low_cmd_publisher_.CloseChannel(); | Statement / continuation | Contributes low_cmd_publisher_.CloseChannel(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | is_closed_ = true; | Configuration field | Sets is_closed_ to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | throw; | Statement / continuation | Contributes throw; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | /** @brief Disables custom upper-body control and closes transport channels. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 115 | ~ArmController() { | Statement / continuation | Contributes ~ArmController() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | Close(); | Statement / continuation | Contributes Close(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | /** @brief ArmController instances cannot be copied. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 120 | ArmController(const ArmController &) = delete; | Statement / continuation | Contributes ArmController(const ArmController &) = delete; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | /** @brief ArmController instances cannot be copy-assigned. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 123 | ArmController &operator=(const ArmController &) = delete; | Statement / continuation | Contributes ArmController &operator=(const ArmController &) = delete; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | /** @brief ArmController instances cannot be moved. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 126 | ArmController(ArmController &&) = delete; | Statement / continuation | Contributes ArmController(ArmController &&) = delete; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | /** @brief ArmController instances cannot be move-assigned. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 129 | ArmController &operator=(ArmController &&) = delete; | Statement / continuation | Contributes ArmController &operator=(ArmController &&) = delete; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 132 | * @brief Queues a target for one named arm joint. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 133 | * @param joint_idx K1/T1 arm joint to control. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 134 | * @param target_rad Target joint position in radians. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 135 | * @param duration_ms Motion duration in milliseconds. Values below 50 ms | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 136 | * are raised to 50 ms. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 137 | * @return This controller, enabling chained ControlArm() calls. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 138 | * @note The command is not transmitted until Finish() is called. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 139 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 140 | ArmController &ControlArm(ArmJoint joint_idx, | Statement / continuation | Contributes ArmController &ControlArm(ArmJoint joint_idx, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | float target_rad, | Statement / continuation | Contributes float target_rad, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | float duration_ms) { | Statement / continuation | Contributes float duration_ms) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | return ControlArm(static_cast&lt;int&gt;(joint_idx), target_rad, duration_ms); | Statement / continuation | Contributes return ControlArm(static_cast&lt;int&gt;(joint_idx), target_rad, duration_ms); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 147 | * @brief Queues a target using a raw K1/T1 joint index. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 148 | * @param joint_idx Joint index in the inclusive range 2 through 9. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 149 | * @param target_rad Target joint position in radians. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 150 | * @param duration_ms Motion duration in milliseconds. Values below 50 ms | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 151 | * are raised to 50 ms. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 152 | * @return This controller, enabling chained ControlArm() calls. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 153 | * @note An index outside 2 through 9 is silently ignored. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 154 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 155 | ArmController &ControlArm(int joint_idx, | Statement / continuation | Contributes ArmController &ControlArm(int joint_idx, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | float target_rad, | Statement / continuation | Contributes float target_rad, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | float duration_ms) { | Statement / continuation | Contributes float duration_ms) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | if (joint_idx &lt; kArmJointStart \|\| joint_idx &gt; kArmJointEnd) { | Statement / continuation | Contributes if (joint_idx &lt; kArmJointStart \|\| joint_idx &gt; kArmJointEnd) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | return *this; | Statement / continuation | Contributes return *this; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | duration_ms = std::max(50.0f, duration_ms); | Configuration field | Sets duration_ms to std::max(50.0f, duration_ms);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | pending_actions_[joint_idx] = PendingAction{ | Statement / continuation | Contributes pending_actions_[joint_idx] = PendingAction{ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | target_rad, | Statement / continuation | Contributes target_rad, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | duration_ms / 1000.0f, | Statement / continuation | Contributes duration_ms / 1000.0f, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 | return *this; | Statement / continuation | Contributes return *this; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 171 | * @brief Executes all queued arm targets as synchronized linear motions. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 172 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | * Each joint uses its own requested duration. Shorter motions hold their | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 174 | * final position while longer motions complete. Pending actions are cleared | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 | * before the method returns. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 176 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | * @return `true` when no targets were queued or every low-level publish | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 178 | * succeeded; `false` if any publish failed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 179 | * @warning This method is blocking for the longest queued duration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 180 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 181 | bool Finish() { | Statement / continuation | Contributes bool Finish() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | if (pending_actions_.empty()) { | Statement / continuation | Contributes if (pending_actions_.empty()) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | return true; | Statement / continuation | Contributes return true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | std::unordered_map&lt;int, PlannedTask&gt; tasks; | Configuration field | Sets std to :unordered_map&lt;int, PlannedTask&gt; tasks;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | float max_duration = 0.0f; | Statement / continuation | Contributes float max_duration = 0.0f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | for (const auto &action : pending_actions_) { | Statement / continuation | Contributes for (const auto &action : pending_actions_) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | const float duration = action.second.duration_seconds; | Statement / continuation | Contributes const float duration = action.second.duration_seconds; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | max_duration = std::max(max_duration, duration); | Configuration field | Sets max_duration to std::max(max_duration, duration);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | tasks[action.first] = PlannedTask{ | Statement / continuation | Contributes tasks[action.first] = PlannedTask{ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | tracker_.GetJointQ(action.first), | Statement / continuation | Contributes tracker_.GetJointQ(action.first), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | action.second.target_rad, | Statement / continuation | Contributes action.second.target_rad, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | duration, | Statement / continuation | Contributes duration, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | bool success = true; | Statement / continuation | Contributes bool success = true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | const auto start_time = std::chrono::steady_clock::now(); | Statement / continuation | Contributes const auto start_time = std::chrono::steady_clock::now(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | while (true) { | Statement / continuation | Contributes while (true) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | const float elapsed = std::chrono::duration&lt;float&gt;( | Statement / continuation | Contributes const float elapsed = std::chrono::duration&lt;float&gt;( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | std::chrono::steady_clock::now() - start_time) | Configuration field | Sets std to :chrono::steady_clock::now() - start_time). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | .count(); | Statement / continuation | Contributes .count(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | if (elapsed &gt; max_duration + 0.02f) { | Statement / continuation | Contributes if (elapsed &gt; max_duration + 0.02f) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | break; | Statement / continuation | Contributes break; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | booster_interface::msg::LowCmd cmd_msg; | Configuration field | Sets booster_interface to :msg::LowCmd cmd_msg;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | std::vector&lt;booster_interface::msg::MotorCmd&gt; cmd_list( | Configuration field | Sets std to :vector&lt;booster_interface::msg::MotorCmd&gt; cmd_list(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | kLowLevelJointCount); | Statement / continuation | Contributes kLowLevelJointCount); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | const std::vector&lt;float&gt; current_real_q = tracker_.GetAllQ(); | Statement / continuation | Contributes const std::vector&lt;float&gt; current_real_q = tracker_.GetAllQ(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | for (std::size_t i = 0; i &lt; kLowLevelJointCount; ++i) { | Statement / continuation | Contributes for (std::size_t i = 0; i &lt; kLowLevelJointCount; ++i) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | booster_interface::msg::MotorCmd motor; | Configuration field | Sets booster_interface to :msg::MotorCmd motor;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | motor.mode(0x0A); | Statement / continuation | Contributes motor.mode(0x0A); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | motor.dq(0.0f); | Statement / continuation | Contributes motor.dq(0.0f); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | motor.tau(0.0f); | Statement / continuation | Contributes motor.tau(0.0f); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | auto task_it = tasks.find(static_cast&lt;int&gt;(i)); | Statement / continuation | Contributes auto task_it = tasks.find(static_cast&lt;int&gt;(i)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | if (task_it != tasks.end()) { | Statement / continuation | Contributes if (task_it != tasks.end()) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | const PlannedTask &task = task_it-&gt;second; | Statement / continuation | Contributes const PlannedTask &task = task_it-&gt;second; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | const float progress = std::min(1.0f, elapsed / task.duration_seconds); | Statement / continuation | Contributes const float progress = std::min(1.0f, elapsed / task.duration_seconds); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | const float target_q = | Statement / continuation | Contributes const float target_q = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | task.start_q + (task.end_q - task.start_q) * progress; | Statement / continuation | Contributes task.start_q + (task.end_q - task.start_q) * progress; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | motor.q(target_q); | Statement / continuation | Contributes motor.q(target_q); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | motor.kp(60.0f); | Statement / continuation | Contributes motor.kp(60.0f); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | motor.kd(3.0f); | Statement / continuation | Contributes motor.kd(3.0f); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | } else if (i &gt;= static_cast&lt;std::size_t&gt;(kArmJointStart) && i &lt;= static_cast&lt;std::size_t&gt;(kArmJointEnd)) { | Statement / continuation | Contributes } else if (i &gt;= static_cast&lt;std::size_t&gt;(kArmJointStart) && i &lt;= static_cast&lt;std::size_t&gt;(kArmJointEnd)) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | motor.q(current_real_q.at(i)); | Statement / continuation | Contributes motor.q(current_real_q.at(i)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | motor.kp(60.0f); | Statement / continuation | Contributes motor.kp(60.0f); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | motor.kd(3.0f); | Statement / continuation | Contributes motor.kd(3.0f); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 | } else { | Statement / continuation | Contributes } else { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | motor.q(0.0f); | Statement / continuation | Contributes motor.q(0.0f); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | motor.kp(0.0f); | Statement / continuation | Contributes motor.kp(0.0f); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | motor.kd(0.0f); | Statement / continuation | Contributes motor.kd(0.0f); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | cmd_list[i] = std::move(motor); | Statement / continuation | Contributes cmd_list[i] = std::move(motor); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | cmd_msg.motor_cmd(std::move(cmd_list)); | Statement / continuation | Contributes cmd_msg.motor_cmd(std::move(cmd_list)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | success = low_cmd_publisher_.Write(&cmd_msg) && success; | Configuration field | Sets success to low_cmd_publisher_.Write(&cmd_msg) && success;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | std::this_thread::sleep_for(std::chrono::milliseconds(10)); | Configuration field | Sets std to :this_thread::sleep_for(std::chrono::milliseconds(10));. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | pending_actions_.clear(); | Statement / continuation | Contributes pending_actions_.clear(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | return success; | Statement / continuation | Contributes return success; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 252 | * @brief Disables upper-body custom control and releases all channels. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 253 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | * This method is idempotent. It discards queued targets. A failure to | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 255 | * disable the robot action is logged and channel cleanup still proceeds. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 256 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 257 | void Close() { | Statement / continuation | Contributes void Close() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | if (is_closed_) { | Statement / continuation | Contributes if (is_closed_) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | if (!RetryApiCall([this]() { return client_.UpperBodyCustomControl(false); }, | Statement / continuation | Contributes if (!RetryApiCall([this]() { return client_.UpperBodyCustomControl(false); }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | "Disable UpperBodyCustomControl", | Statement / continuation | Contributes "Disable UpperBodyCustomControl", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | 3, | Statement / continuation | Contributes 3, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | std::chrono::seconds(1))) { | Configuration field | Sets std to :chrono::seconds(1))) {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | std::cerr &lt;&lt; "[WARN] Failed to disable UpperBodyCustomControl." | Configuration field | Sets std to :cerr &lt;&lt; "[WARN] Failed to disable UpperBodyCustomControl.". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | &lt;&lt; std::endl; | Statement / continuation | Contributes &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | tracker_.CloseChannel(); | Statement / continuation | Contributes tracker_.CloseChannel(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 | low_cmd_publisher_.CloseChannel(); | Statement / continuation | Contributes low_cmd_publisher_.CloseChannel(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | pending_actions_.clear(); | Statement / continuation | Contributes pending_actions_.clear(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | is_closed_ = true; | Configuration field | Sets is_closed_ to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 274 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | class LowStateTracker { | Statement / continuation | Contributes class LowStateTracker { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | LowStateTracker() : | Statement / continuation | Contributes LowStateTracker() : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | joint_positions_(kLowLevelJointCount, 0.0f), | Statement / continuation | Contributes joint_positions_(kLowLevelJointCount, 0.0f), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | channel_subscriber_( | Statement / continuation | Contributes channel_subscriber_( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | kTopicLowState, | Statement / continuation | Contributes kTopicLowState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 | [this](const void *msg) { HandleMessage(msg); }) { | Statement / continuation | Contributes [this](const void *msg) { HandleMessage(msg); }) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | void InitChannel() { | Statement / continuation | Contributes void InitChannel() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 | channel_subscriber_.InitChannel(); | Statement / continuation | Contributes channel_subscriber_.InitChannel(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 | void CloseChannel() { | Statement / continuation | Contributes void CloseChannel() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | channel_subscriber_.CloseChannel(); | Statement / continuation | Contributes channel_subscriber_.CloseChannel(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 | bool Ready() const { | Statement / continuation | Contributes bool Ready() const { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 295 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Configuration field | Sets std to :lock_guard&lt;std::mutex&gt; lock(mutex_);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | return ready_; | Statement / continuation | Contributes return ready_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 | float GetJointQ(int joint_idx) const { | Statement / continuation | Contributes float GetJointQ(int joint_idx) const { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 300 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Configuration field | Sets std to :lock_guard&lt;std::mutex&gt; lock(mutex_);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | if (joint_idx &lt; 0 \|\| joint_idx &gt;= static_cast&lt;int&gt;(joint_positions_.size())) { | Statement / continuation | Contributes if (joint_idx &lt; 0 \|\| joint_idx &gt;= static_cast&lt;int&gt;(joint_positions_.size())) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | return 0.0f; | Statement / continuation | Contributes return 0.0f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 304 | return joint_positions_[joint_idx]; | Statement / continuation | Contributes return joint_positions_[joint_idx]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 306 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 307 | std::vector&lt;float&gt; GetAllQ() const { | Configuration field | Sets std to :vector&lt;float&gt; GetAllQ() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 308 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Configuration field | Sets std to :lock_guard&lt;std::mutex&gt; lock(mutex_);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 309 | return joint_positions_; | Statement / continuation | Contributes return joint_positions_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 313 | void HandleMessage(const void *msg) { | Statement / continuation | Contributes void HandleMessage(const void *msg) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 314 | const auto *low_state = | Statement / continuation | Contributes const auto *low_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 | static_cast&lt;const booster_interface::msg::LowState *&gt;(msg); | Statement / continuation | Contributes static_cast&lt;const booster_interface::msg::LowState *&gt;(msg); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Configuration field | Sets std to :lock_guard&lt;std::mutex&gt; lock(mutex_);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | const auto &motor_states = low_state-&gt;motor_state_parallel(); | Statement / continuation | Contributes const auto &motor_states = low_state-&gt;motor_state_parallel(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | const std::size_t count = std::min(motor_states.size(), joint_positions_.size()); | Statement / continuation | Contributes const std::size_t count = std::min(motor_states.size(), joint_positions_.size()); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 319 | for (std::size_t i = 0; i &lt; count; ++i) { | Statement / continuation | Contributes for (std::size_t i = 0; i &lt; count; ++i) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 320 | joint_positions_[i] = motor_states[i].q(); | Statement / continuation | Contributes joint_positions_[i] = motor_states[i].q(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 322 | ready_ = true; | Configuration field | Sets ready_ to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 324 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 325 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 327 | bool ready_{false}; | Statement / continuation | Contributes bool ready_{false}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 | std::vector&lt;float&gt; joint_positions_; | Configuration field | Sets std to :vector&lt;float&gt; joint_positions_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | ChannelSubscriber&lt;booster_interface::msg::LowState&gt; channel_subscriber_; | Statement / continuation | Contributes ChannelSubscriber&lt;booster_interface::msg::LowState&gt; channel_subscriber_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 332 | struct PendingAction { | Statement / continuation | Contributes struct PendingAction { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 333 | float target_rad; | Statement / continuation | Contributes float target_rad; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 334 | float duration_seconds; | Statement / continuation | Contributes float duration_seconds; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 335 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 336 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 337 | struct PlannedTask { | Statement / continuation | Contributes struct PlannedTask { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 338 | float start_q; | Statement / continuation | Contributes float start_q; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 339 | float end_q; | Statement / continuation | Contributes float end_q; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 340 | float duration_seconds; | Statement / continuation | Contributes float duration_seconds; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 341 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 342 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 343 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | template &lt;typename Func&gt; | Statement / continuation | Contributes template &lt;typename Func&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 345 | bool RetryApiCall(Func &&func, | Statement / continuation | Contributes bool RetryApiCall(Func &&func, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 | const std::string &description, | Statement / continuation | Contributes const std::string &description, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 | int max_retries, | Statement / continuation | Contributes int max_retries, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 348 | std::chrono::milliseconds delay) { | Configuration field | Sets std to :chrono::milliseconds delay) {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | for (int attempt = 0; attempt &lt; max_retries; ++attempt) { | Statement / continuation | Contributes for (int attempt = 0; attempt &lt; max_retries; ++attempt) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 350 | const int32_t ret = func(); | Statement / continuation | Contributes const int32_t ret = func(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 351 | if (ret == kRpcStatusCodeSuccess) { | Statement / continuation | Contributes if (ret == kRpcStatusCodeSuccess) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 352 | return true; | Statement / continuation | Contributes return true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 353 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 354 | if (ret == kRpcStatusCodeTimeout) { | Statement / continuation | Contributes if (ret == kRpcStatusCodeTimeout) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 355 | std::cerr &lt;&lt; "[WARN] '" &lt;&lt; description | Configuration field | Sets std to :cerr &lt;&lt; "[WARN] '" &lt;&lt; description. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | &lt;&lt; "' failed (RPC Timeout 100). Retrying " | Statement / continuation | Contributes &lt;&lt; "' failed (RPC Timeout 100). Retrying " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 357 | &lt;&lt; (attempt + 1) &lt;&lt; "/" &lt;&lt; max_retries &lt;&lt; "..." | Statement / continuation | Contributes &lt;&lt; (attempt + 1) &lt;&lt; "/" &lt;&lt; max_retries &lt;&lt; "..." to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 358 | &lt;&lt; std::endl; | Statement / continuation | Contributes &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 359 | std::this_thread::sleep_for(delay); | Configuration field | Sets std to :this_thread::sleep_for(delay);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | continue; | Statement / continuation | Contributes continue; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 361 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 362 | std::cerr &lt;&lt; "[ERROR] '" &lt;&lt; description | Configuration field | Sets std to :cerr &lt;&lt; "[ERROR] '" &lt;&lt; description. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | &lt;&lt; "' failed, code = " &lt;&lt; ret &lt;&lt; std::endl; | Statement / continuation | Contributes &lt;&lt; "' failed, code = " &lt;&lt; ret &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | return false; | Statement / continuation | Contributes return false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 365 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 366 | return false; | Statement / continuation | Contributes return false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 368 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 369 | bool WaitForTrackerReady(std::chrono::milliseconds timeout) { | Statement / continuation | Contributes bool WaitForTrackerReady(std::chrono::milliseconds timeout) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 370 | const auto start = std::chrono::steady_clock::now(); | Statement / continuation | Contributes const auto start = std::chrono::steady_clock::now(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 371 | while (!tracker_.Ready()) { | Statement / continuation | Contributes while (!tracker_.Ready()) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 372 | if (std::chrono::steady_clock::now() - start &gt; timeout) { | Statement / continuation | Contributes if (std::chrono::steady_clock::now() - start &gt; timeout) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 373 | return false; | Statement / continuation | Contributes return false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 374 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 375 | std::this_thread::sleep_for(std::chrono::milliseconds(10)); | Configuration field | Sets std to :this_thread::sleep_for(std::chrono::milliseconds(10));. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 377 | return true; | Statement / continuation | Contributes return true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 378 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 379 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 380 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | static constexpr int kArmJointStart = 2; | Statement / continuation | Contributes static constexpr int kArmJointStart = 2; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 382 | static constexpr int kArmJointEnd = 9; | Statement / continuation | Contributes static constexpr int kArmJointEnd = 9; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 383 | static constexpr std::size_t kLowLevelJointCount = kJointCnt; | Statement / continuation | Contributes static constexpr std::size_t kLowLevelJointCount = kJointCnt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 384 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 385 | B1LocoClient client_; | Statement / continuation | Contributes B1LocoClient client_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 386 | ChannelPublisher&lt;booster_interface::msg::LowCmd&gt; low_cmd_publisher_; | Statement / continuation | Contributes ChannelPublisher&lt;booster_interface::msg::LowCmd&gt; low_cmd_publisher_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 387 | LowStateTracker tracker_; | Statement / continuation | Contributes LowStateTracker tracker_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 388 | std::unordered_map&lt;int, PendingAction&gt; pending_actions_; | Configuration field | Sets std to :unordered_map&lt;int, PendingAction&gt; pending_actions_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | bool is_closed_{false}; | Statement / continuation | Contributes bool is_closed_{false}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 390 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 391 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 392 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 393 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 394 | } // namespace booster::robot::b1 | Statement / continuation | Contributes } // namespace booster::robot::b1 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | #endif // __BOOSTER_ROBOTICS_SDK_ARM_CONTROLLER_HPP__ | Preprocessor directive | Applies #endif // __BOOSTER_ROBOTICS_SDK_ARM_CONTROLLER_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |

<a id="f-1fde9555066adf"></a>

#### 10.746 Booster_T2/docs/section05/audio_api.txt

- Package and format — · text · mode depends on caller. 482 lines.
- Role audio api — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  
    2  ---------------- audio_manager.h ----------------
    3  #pragma once
    4  
    5  #include <cstdint>
    6  #include <functional>
    7  #include <memory>
    8  #include <mutex>
    9  #include <string>
   10  #include <unordered_map>
   11  #include <vector>
   12  
   13  #include <booster/idl/audio/AudioErrorTopic.h>
   14  #include <booster/idl/audio/AudioEventTopic.h>
   15  #include <booster/idl/audio/AudioProgressTopic.h>
   16  #include <booster/idl/audio/BluetoothEventTopic.h>
   17  #include <booster/robot/audio/audio_types.h>
   18  #include <booster/robot/channel/channel_subscriber.hpp>
   19  #include <booster/robot/rpc/rpc_client.hpp>
   20  #include <booster/third_party/nlohmann_json/json.hpp>
   21  
   22  namespace booster {
   23  namespace robot {
   24  namespace audio {
   25  
   26  class AudioPlayer;
   27  class AudioRecorder;
   28  class AudioLocalizer;
   29  class AudioCaptureStream;
   30  
   31  /**
   32   * @brief Entry point for the audio service.
   33   *
   34   * The manager owns RPC/topic resources and creates player, recorder, localizer
   35   * and capture-stream objects.
   36   *
   37   * @note Supported model: K1 | T1 | T2
   38   * @note Availability of Bluetooth, NAEC, and device-specific backends depends
   39   * on installed hardware and the running audio service.
   40   */
   41  class AudioManager {
   42  public:
   43      using Json = nlohmann::json;
   44      using ProgressCallback = std::function<void(const booster_msgs::audio::AudioProgressTopic &)>;
   45      using EventCallback = std::function<void(const booster_msgs::audio::AudioEventTopic &)>;
   46      using ErrorCallback = std::function<void(const booster_msgs::audio::AudioErrorTopic &)>;
   47      using BluetoothEventCallback =
   48          std::function<void(const booster_msgs::audio::BluetoothEventTopic &)>;
   49  
   50      /** @brief Constructs an uninitialized manager. */
   51      AudioManager();
   52      /** @brief Releases service resources and listeners. */
   53      ~AudioManager();
   54  
   55      /** @brief Registers this client with the audio service. @return 0 on success. */
   56      int32_t Init();
   57      /** @brief Stops callbacks and releases all RPC resources. */
   58      void Shutdown();
   59  
   60      /** @brief Returns whether Init() completed successfully. */
   61      bool IsInitialized() const;
   62      /** @brief Returns the service-unique client identifier. */
   63      std::string GetClientId() const;
   64      /** @brief Generates a request identifier suitable for diagnostics. */
   65      std::string GenerateRequestId();
   66  
   67      /** @brief Creates a player owned by this manager. */
   68      std::shared_ptr<AudioPlayer> CreatePlayer();
   69      /** @brief Creates a recorder owned by this manager. */
   70      std::shared_ptr<AudioRecorder> CreateRecorder();
   71      /** @brief Creates a direction-of-arrival localizer. */
   72      std::shared_ptr<AudioLocalizer> CreateLocalizer();
   73      /** @brief Creates a raw/NAEC capture stream. */
   74      std::shared_ptr<AudioCaptureStream> CreateCaptureStream();
   75  
   76      /** @brief Sets the system output volume in the range accepted by the service. */
   77      int32_t SetSystemVolume(float volume);
   78      /** @brief Reads the system output volume. */
   79      int32_t GetSystemVolume(float *volume);
   80      /** @brief Enables or disables system mute. */
   81      int32_t SetSystemMute(bool mute);
   82      /** @brief Reads the system mute state. */
   83      int32_t GetSystemMute(bool *mute);
   84      /** @brief Enumerates input or output devices. */
   85      int32_t GetDevices(AudioDeviceQueryType query_type, std::vector<AudioDeviceInfo> *devices);
   86  
   87      /** @brief Starts Bluetooth discovery (hardware/service dependent). */
   88      int32_t StartBluetoothScan(const BluetoothScanOptions &options);
   89      /** @brief Stops Bluetooth discovery. */
   90      int32_t StopBluetoothScan();
   91      /** @brief Gets known Bluetooth devices, optionally including unpaired devices. */
   92      int32_t GetBluetoothDevices(bool include_unpaired, std::vector<BluetoothDeviceInfo> *devices);
   93      /** @brief Pairs/connects a Bluetooth endpoint and optionally changes the default route. */
   94      int32_t ConnectBluetoothDevice(
   95          const BluetoothConnectOptions &options, BluetoothConnectResult *result);
   96      /** @brief Disconnects a Bluetooth endpoint by address. */
   97      int32_t DisconnectBluetoothDevice(const std::string &address);
   98      /** @brief Removes pairing/trust information for a Bluetooth endpoint. */
   99      int32_t ForgetBluetoothDevice(const std::string &address);
  100      /** @brief Installs a callback for playback/recording progress events. */
  101      void SetProgressCallback(ProgressCallback callback);
  102      /** @brief Installs a callback for audio events. */
  103      void SetEventCallback(EventCallback callback);
  104      /** @brief Installs a callback for service errors. */
  105      void SetErrorCallback(ErrorCallback callback);
  106      /** @brief Installs a callback for Bluetooth state events. */
  107      void SetBluetoothEventCallback(BluetoothEventCallback callback);
  108  
  109  private:
  110      friend class AudioPlayer;
  111      friend class AudioRecorder;
  112      friend class AudioCaptureStream;
  113      friend class AudioLocalizer;
  114  
  115      enum class ServiceMethod : int32_t {
  116          kRegisterClient = 0,
  117          kInitPlayer,
  118          kStartPlayer,
  119          kPausePlayer,
  120          kStopPlayer,
  121          kResetPlayer,
  122          kDestroyPlayer,
  123          kSetPlayerVolume,
  124          kGetPlayerInfo,
  125          kSendPcmData,
  126          kInitRecorder,
  127          kStartRecorder,
  128          kPauseRecorder,
  129          kStopRecorder,
  130          kDestroyRecorder,
  131          kGetRecorderInfo,
  132          kGetDoaAngle,
  133          kSetSystemVolume,
  134          kGetSystemVolume,
  135          kSetSystemMute,
  136          kGetSystemMute,
  137          kInitCaptureStream,
  138          kStartCaptureStream,
  139          kPauseCaptureStream,
  140          kStopCaptureStream,
  141          kDestroyCaptureStream,
  142          kGetCaptureStreamInfo,
  143          kGetDevices,
  144          kSetPreferredDevice,
  145          kStartBluetoothScan,
  146          kStopBluetoothScan,
  147          kGetBluetoothDevices,
  148          kConnectBluetoothDevice,
  149          kDisconnectBluetoothDevice,
  150          kForgetBluetoothDevice,
  151      };
  152  
  153      static_assert(static_cast<int32_t>(ServiceMethod::kForgetBluetoothDevice) == 34,
  154                    "AudioManager::ServiceMethod must stay in lock-step with"
  155                    " booster::audio::AudioRpcMethod (bluetooth methods occupy 29..34)");
  156  
  157      int32_t CallService(ServiceMethod method, const Json &request, Json *response = nullptr,
  158          int64_t timeout_ms = 1000);
  159  
  160      int64_t AddProgressListener(ProgressCallback callback);
  161  
  162      void RemoveProgressListener(int64_t listener_id);
  163      int64_t AddEventListener(EventCallback callback);
  164      void RemoveEventListener(int64_t listener_id);
  165      int64_t AddErrorListener(ErrorCallback callback);
  166      void RemoveErrorListener(int64_t listener_id);
  167      int64_t AddBluetoothEventListener(BluetoothEventCallback callback);
  168      void RemoveBluetoothEventListener(int64_t listener_id);
  169  
  170      int32_t RegisterClientLocked();
  171      void PrewarmRpcClientsLocked();
  172      int32_t SendRequestLocked(ServiceMethod method, Json request, Json *response, int64_t timeout_ms,
  173          bool inject_client_meta);
  174      std::shared_ptr<booster::robot::RpcClient> GetOrCreateRpcClientLocked(ServiceMethod method);
  175      void EnsureTopicSubscribersLocked();
  176      // Topic callbacks take a snapshot of the registered listeners before invoking any
  177      // user-provided code. This keeps listener dispatch stable even if callbacks add/remove
  178      // listeners, and avoids calling external code while holding mutex_.
  179      void HandleProgress(const void *msg);
  180      void HandleEvent(const void *msg);
  181      void HandleError(const void *msg);
  182      void HandleBluetoothEvent(const void *msg);
  183  
  184      static const char *GetRpcChannelName(ServiceMethod method);
  185  
  186      mutable std::mutex mutex_;
  187      bool initialized_{false};
  188      std::string client_id_;
  189      int64_t next_request_sequence_{1};
  190      std::unordered_map<ServiceMethod, std::shared_ptr<booster::robot::RpcClient>> rpc_clients_;
  191      ProgressCallback progress_callback_;
  192      EventCallback event_callback_;
  193      ErrorCallback error_callback_;
  194      BluetoothEventCallback bluetooth_event_callback_;
  195      int64_t next_listener_id_{1};
  196      std::unordered_map<int64_t, ProgressCallback> progress_listeners_;
  197      std::unordered_map<int64_t, EventCallback> event_listeners_;
  198      std::unordered_map<int64_t, ErrorCallback> error_listeners_;
  199      std::unordered_map<int64_t, BluetoothEventCallback> bluetooth_event_listeners_;
  200      std::shared_ptr<booster::robot::ChannelSubscriber<booster_msgs::audio::AudioProgressTopic>>
  201          progress_subscriber_;
  202      std::shared_ptr<booster::robot::ChannelSubscriber<booster_msgs::audio::AudioEventTopic>>
  203          event_subscriber_;
  204      std::shared_ptr<booster::robot::ChannelSubscriber<booster_msgs::audio::AudioErrorTopic>>
  205          error_subscriber_;
  206      std::shared_ptr<booster::robot::ChannelSubscriber<booster_msgs::audio::BluetoothEventTopic>>
  207          bluetooth_event_subscriber_;
  208  };
  209  
  210  } // namespace audio
  211  } // namespace robot
  212  } // namespace booster
  213  
  214  ---------------- audio_player.h ----------------
  215  #pragma once
  216  
  217  #include <cstddef>
  218  #include <cstdint>
  219  #include <memory>
  220  #include <string>
  221  
  222  #include <booster/robot/audio/audio_types.h>
  223  
  224  namespace booster {
  225  namespace robot {
  226  namespace audio {
  227  
  228  class AudioManager;
  229  
  230  /**
  231   * @brief Controls one playback session through AudioManager.
  232   * @note Supported model: K1 | T1 | T2
  233   */
  234  class AudioPlayer {
  235  public:
  236      /** @brief Creates a player associated with @p audio_manager. */
  237      explicit AudioPlayer(AudioManager &audio_manager);
  238      ~AudioPlayer();
  239  
  240      AudioPlayer(const AudioPlayer &) = delete;
  241      AudioPlayer &operator=(const AudioPlayer &) = delete;
  242  
  243      /** @brief Initializes the source and format. */
  244      int32_t Init(const PlayerInitOptions &options);
  245      /** @brief Starts or resumes playback. */
  246      int32_t Start();
  247      /** @brief Pauses playback. */
  248      int32_t Pause();
  249      /** @brief Stops playback and resets the play cursor. */
  250      int32_t Stop();
  251      /** @brief Resets a stopped/completed player for reuse. */
  252      int32_t Reset();
  253      /** @brief Destroys the service-side session. */
  254      int32_t Destroy();
  255      /** @brief Alias for Destroy(), retained for lifecycle compatibility. */
  256      int32_t Release();
  257  
  258      /** @brief Sets the session volume. */
  259      int32_t SetVolume(float volume);
  260      /** @brief Selects an output endpoint by AudioDeviceInfo::device_id. */
  261      int32_t SetPreferredDevice(const std::string &device_id);
  262      /** @brief Reads the cached playback information. */
  263      int32_t GetInfo(PlayerInfo *out) const;
  264      /** @brief Appends PCM bytes when source_type is kPcmStream. */
  265      int32_t PushPcmStream(const uint8_t *data, size_t size);
  266  
  267      /** @brief Returns the service session identifier. */
  268      int64_t GetSessionId() const;
  269      /** @brief Returns the most recently observed state without an RPC. */
  270      PlayerState GetCachedState() const;
  271  
  272      /** @brief Registers a state-change callback. */
  273      void SetStateCallback(PlayerStateCallback callback);
  274      /** @brief Registers a progress callback. */
  275      void SetProgressCallback(PlayerProgressCallback callback);
  276      /** @brief Registers a completion callback. */
  277      void SetCompletionCallback(PlayerCompletionCallback callback);
  278      /** @brief Registers an error callback. */
  279      void SetErrorCallback(PlayerErrorCallback callback);
  280  
  281  private:
  282      struct StateData;
  283  
  284      void EnsureTopicListenersRegistered();
  285  
  286      static PlayerState ParsePlayerState(int32_t raw_state);
  287  
  288      AudioManager *audio_manager_{nullptr};
  289      int64_t progress_listener_id_{0};
  290      int64_t error_listener_id_{0};
  291      std::shared_ptr<StateData> state_;
  292  };
  293  
  294  } // namespace audio
  295  } // namespace robot
  296  } // namespace booster
  297  
  298  ---------------- audio_recorder.h ----------------
  299  #pragma once
  300  
  301  #include <cstdint>
  302  #include <memory>
  303  #include <string>
  304  
  305  #include <booster/robot/audio/audio_types.h>
  306  
  307  namespace booster {
  308  namespace robot {
  309  namespace audio {
  310  
  311  class AudioManager;
  312  
  313  /**
  314   * @brief Controls one recording session through AudioManager.
  315   * @note Supported model: K1 | T1 | T2
  316   */
  317  class AudioRecorder {
  318  public:
  319      /** @brief Creates a recorder associated with @p audio_manager. */
  320      explicit AudioRecorder(AudioManager &audio_manager);
  321      ~AudioRecorder();
  322  
  323      AudioRecorder(const AudioRecorder &) = delete;
  324      AudioRecorder &operator=(const AudioRecorder &) = delete;
  325  
  326      /** @brief Initializes output path and PCM format. */
  327      int32_t Init(const RecorderInitOptions &options);
  328      /** @brief Starts or resumes recording. */
  329      int32_t Start();
  330      /** @brief Pauses recording. */
  331      int32_t Pause();
  332      /** @brief Stops recording and finalizes the output. */
  333      int32_t Stop();
  334      /** @brief Destroys the service-side recording session. */
  335      int32_t Destroy();
  336      /** @brief Alias for Destroy(), retained for lifecycle compatibility. */
  337      int32_t Release();
  338  
  339      int32_t GetInfo(RecorderInfo *out) const;
  340      /** @brief Selects an input endpoint by AudioDeviceInfo::device_id. */
  341      int32_t SetPreferredDevice(const std::string &device_id);
  342      /** @brief Reads cached recording information. */
  343  
  344      /** @brief Returns the service session identifier. */
  345      int64_t GetSessionId() const;
  346      /** @brief Returns the most recently observed state without an RPC. */
  347      RecorderState GetCachedState() const;
  348  
  349      /** @brief Registers a state-change callback. */
  350      void SetStateCallback(RecorderStateCallback callback);
  351      /** @brief Registers a progress callback. */
  352      void SetProgressCallback(RecorderProgressCallback callback);
  353      /** @brief Registers an error callback. */
  354      void SetErrorCallback(RecorderErrorCallback callback);
  355  
  356  private:
  357      struct StateData;
  358  
  359      void EnsureTopicListenersRegistered();
  360      int32_t WaitForCachedState(
  361          RecorderState expected_state,
  362          int attempts = 10,
  363          int64_t poll_interval_ms = 200) const;
  364      static RecorderState ParseRecorderState(int32_t raw_state);
  365  
  366      AudioManager *audio_manager_{nullptr};
  367      int64_t progress_listener_id_{0};
  368      int64_t error_listener_id_{0};
  369      std::shared_ptr<StateData> state_;
  370  };
  371  
  372  } // namespace audio
  373  } // namespace robot
  374  } // namespace booster
  375  
  376  ---------------- audio_localizer.h ----------------
  377  #pragma once
  378  
  379  #include <cstdint>
  380  
  381  namespace booster {
  382  namespace robot {
  383  namespace audio {
  384  
  385  class AudioManager;
  386  
  387  /**
  388   * @brief Provides microphone direction-of-arrival (DOA) estimates.
  389   * @note Supported only when the robot has a compatible microphone array and
  390   * localizer backend; otherwise the service returns kAudioErrNotSupported.
  391   */
  392  class AudioLocalizer {
  393  public:
  394      /** @brief Creates a localizer associated with @p audio_manager. */
  395      explicit AudioLocalizer(AudioManager &audio_manager);
  396      ~AudioLocalizer();
  397  
  398      /** @brief Gets the current DOA angle in degrees. */
  399      int32_t GetDoaAngle(int *angle_deg) const;
  400  
  401  private:
  402      AudioManager *audio_manager_{nullptr};
  403  };
  404  
  405  } // namespace audio
  406  } // namespace robot
  407  } // namespace booster
  408  
  409  ---------------- audio_capture_stream.h ----------------
  410  #pragma once
  411  
  412  #include <cstdint>
  413  #include <memory>
  414  #include <string>
  415  
  416  #include <booster/robot/audio/audio_types.h>
  417  
  418  namespace booster {
  419  namespace robot {
  420  namespace audio {
  421  
  422  class AudioManager;
  423  
  424  /**
  425   * @brief Streams microphone PCM frames through callbacks.
  426   *
  427   * @note Supported model: K1 | T1 | T2
  428   * @note Requires the capture backend. NAEC output is hardware/backend
  429   * dependent and may return kAudioErrNotSupported.
  430   */
  431  class AudioCaptureStream {
  432  public:
  433      /** @brief Creates a capture stream associated with @p audio_manager. */
  434      explicit AudioCaptureStream(AudioManager &audio_manager);
  435      ~AudioCaptureStream();
  436  
  437      AudioCaptureStream(const AudioCaptureStream &) = delete;
  438      AudioCaptureStream &operator=(const AudioCaptureStream &) = delete;
  439  
  440      /** @brief Negotiates requested raw/NAEC streams and formats. */
  441      int32_t Init(const AudioCaptureStreamOptions &options);
  442      /** @brief Starts frame delivery. */
  443      int32_t Start();
  444      /** @brief Pauses frame delivery. */
  445      int32_t Pause();
  446      /** @brief Stops frame delivery. */
  447      int32_t Stop();
  448      /** @brief Destroys the service-side stream. */
  449      int32_t Destroy();
  450  
  451      /** @brief Reads negotiated formats and counters. */
  452      int32_t GetInfo(AudioCaptureStreamInfo *out) const;
  453      /** @brief Selects an input endpoint by device identifier. */
  454      int32_t SetPreferredDevice(const std::string &device_id);
  455  
  456      /** @brief Returns the service session identifier. */
  457      int64_t GetSessionId() const;
  458      /** @brief Returns the most recently observed stream state. */
  459      AudioCaptureStreamState GetCachedState() const;
  460  
  461      /** @brief Registers a callback invoked for each captured frame. */
  462      void SetFrameCallback(AudioCaptureFrameCallback callback);
  463      /** @brief Registers a state-change callback. */
  464      void SetStateCallback(AudioCaptureStreamStateCallback callback);
  465      /** @brief Registers an error callback. */
  466      void SetErrorCallback(AudioCaptureStreamErrorCallback callback);
  467  
  468  private:
  469      struct StateData;
  470  
  471      void EnsureErrorListenerRegistered();
  472  
  473      static AudioCaptureStreamState ParseCaptureStreamState(int32_t raw_state);
  474  
  475      AudioManager *audio_manager_{nullptr};
  476      int64_t error_listener_id_{0};
  477      std::shared_ptr<StateData> state_;
  478  };
  479  
  480  } // namespace audio
  481  } // namespace robot
  482  } // namespace booster
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2 | ---------------- audio_manager.h ---------------- | Statement / continuation | Contributes ---------------- audio_manager.h ---------------- to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;functional&gt; | Preprocessor directive | Applies #include &lt;functional&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 | #include &lt;unordered_map&gt; | Preprocessor directive | Applies #include &lt;unordered_map&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 11 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | #include &lt;booster/idl/audio/AudioErrorTopic.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/audio/AudioErrorTopic.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 14 | #include &lt;booster/idl/audio/AudioEventTopic.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/audio/AudioEventTopic.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 15 | #include &lt;booster/idl/audio/AudioProgressTopic.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/audio/AudioProgressTopic.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 16 | #include &lt;booster/idl/audio/BluetoothEventTopic.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/audio/BluetoothEventTopic.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 17 | #include &lt;booster/robot/audio/audio_types.h&gt; | Preprocessor directive | Applies #include &lt;booster/robot/audio/audio_types.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 18 | #include &lt;booster/robot/channel/channel_subscriber.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_subscriber.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 19 | #include &lt;booster/robot/rpc/rpc_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/rpc/rpc_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 20 | #include &lt;booster/third_party/nlohmann_json/json.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/third_party/nlohmann_json/json.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | namespace audio { | Statement / continuation | Contributes namespace audio { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | class AudioPlayer; | Statement / continuation | Contributes class AudioPlayer; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | class AudioRecorder; | Statement / continuation | Contributes class AudioRecorder; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | class AudioLocalizer; | Statement / continuation | Contributes class AudioLocalizer; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | class AudioCaptureStream; | Statement / continuation | Contributes class AudioCaptureStream; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | * @brief Entry point for the audio service. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | * The manager owns RPC/topic resources and creates player, recorder, localizer | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | * and capture-stream objects. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | * @note Availability of Bluetooth, NAEC, and device-specific backends depends | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | * on installed hardware and the running audio service. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | class AudioManager { | Statement / continuation | Contributes class AudioManager { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | using Json = nlohmann::json; | Statement / continuation | Contributes using Json = nlohmann::json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | using ProgressCallback = std::function&lt;void(const booster_msgs::audio::AudioProgressTopic &)&gt;; | Statement / continuation | Contributes using ProgressCallback = std::function&lt;void(const booster_msgs::audio::AudioProgressTopic &)&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | using EventCallback = std::function&lt;void(const booster_msgs::audio::AudioEventTopic &)&gt;; | Statement / continuation | Contributes using EventCallback = std::function&lt;void(const booster_msgs::audio::AudioEventTopic &)&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | using ErrorCallback = std::function&lt;void(const booster_msgs::audio::AudioErrorTopic &)&gt;; | Statement / continuation | Contributes using ErrorCallback = std::function&lt;void(const booster_msgs::audio::AudioErrorTopic &)&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | using BluetoothEventCallback = | Statement / continuation | Contributes using BluetoothEventCallback = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | std::function&lt;void(const booster_msgs::audio::BluetoothEventTopic &)&gt;; | Configuration field | Sets std to :function&lt;void(const booster_msgs::audio::BluetoothEventTopic &)&gt;;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | /** @brief Constructs an uninitialized manager. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 | AudioManager(); | Statement / continuation | Contributes AudioManager(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | /** @brief Releases service resources and listeners. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | ~AudioManager(); | Statement / continuation | Contributes ~AudioManager(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | /** @brief Registers this client with the audio service. @return 0 on success. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | int32_t Init(); | Statement / continuation | Contributes int32_t Init(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | /** @brief Stops callbacks and releases all RPC resources. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | void Shutdown(); | Statement / continuation | Contributes void Shutdown(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | /** @brief Returns whether Init() completed successfully. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | bool IsInitialized() const; | Statement / continuation | Contributes bool IsInitialized() const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | /** @brief Returns the service-unique client identifier. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | std::string GetClientId() const; | Configuration field | Sets std to :string GetClientId() const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | /** @brief Generates a request identifier suitable for diagnostics. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | std::string GenerateRequestId(); | Configuration field | Sets std to :string GenerateRequestId();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | /** @brief Creates a player owned by this manager. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | std::shared_ptr&lt;AudioPlayer&gt; CreatePlayer(); | Configuration field | Sets std to :shared_ptr&lt;AudioPlayer&gt; CreatePlayer();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | /** @brief Creates a recorder owned by this manager. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 70 | std::shared_ptr&lt;AudioRecorder&gt; CreateRecorder(); | Configuration field | Sets std to :shared_ptr&lt;AudioRecorder&gt; CreateRecorder();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | /** @brief Creates a direction-of-arrival localizer. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | std::shared_ptr&lt;AudioLocalizer&gt; CreateLocalizer(); | Configuration field | Sets std to :shared_ptr&lt;AudioLocalizer&gt; CreateLocalizer();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | /** @brief Creates a raw/NAEC capture stream. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | std::shared_ptr&lt;AudioCaptureStream&gt; CreateCaptureStream(); | Configuration field | Sets std to :shared_ptr&lt;AudioCaptureStream&gt; CreateCaptureStream();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | /** @brief Sets the system output volume in the range accepted by the service. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | int32_t SetSystemVolume(float volume); | Statement / continuation | Contributes int32_t SetSystemVolume(float volume); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | /** @brief Reads the system output volume. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 79 | int32_t GetSystemVolume(float *volume); | Statement / continuation | Contributes int32_t GetSystemVolume(float *volume); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | /** @brief Enables or disables system mute. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | int32_t SetSystemMute(bool mute); | Statement / continuation | Contributes int32_t SetSystemMute(bool mute); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | /** @brief Reads the system mute state. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 | int32_t GetSystemMute(bool *mute); | Statement / continuation | Contributes int32_t GetSystemMute(bool *mute); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | /** @brief Enumerates input or output devices. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | int32_t GetDevices(AudioDeviceQueryType query_type, std::vector&lt;AudioDeviceInfo&gt; *devices); | Statement / continuation | Contributes int32_t GetDevices(AudioDeviceQueryType query_type, std::vector&lt;AudioDeviceInfo&gt; *devices); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | /** @brief Starts Bluetooth discovery (hardware/service dependent). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 88 | int32_t StartBluetoothScan(const BluetoothScanOptions &options); | Statement / continuation | Contributes int32_t StartBluetoothScan(const BluetoothScanOptions &options); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | /** @brief Stops Bluetooth discovery. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 90 | int32_t StopBluetoothScan(); | Statement / continuation | Contributes int32_t StopBluetoothScan(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | /** @brief Gets known Bluetooth devices, optionally including unpaired devices. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 92 | int32_t GetBluetoothDevices(bool include_unpaired, std::vector&lt;BluetoothDeviceInfo&gt; *devices); | Statement / continuation | Contributes int32_t GetBluetoothDevices(bool include_unpaired, std::vector&lt;BluetoothDeviceInfo&gt; *devices); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | /** @brief Pairs/connects a Bluetooth endpoint and optionally changes the default route. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 | int32_t ConnectBluetoothDevice( | Statement / continuation | Contributes int32_t ConnectBluetoothDevice( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | const BluetoothConnectOptions &options, BluetoothConnectResult *result); | Statement / continuation | Contributes const BluetoothConnectOptions &options, BluetoothConnectResult *result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | /** @brief Disconnects a Bluetooth endpoint by address. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 97 | int32_t DisconnectBluetoothDevice(const std::string &address); | Statement / continuation | Contributes int32_t DisconnectBluetoothDevice(const std::string &address); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | /** @brief Removes pairing/trust information for a Bluetooth endpoint. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 | int32_t ForgetBluetoothDevice(const std::string &address); | Statement / continuation | Contributes int32_t ForgetBluetoothDevice(const std::string &address); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | /** @brief Installs a callback for playback/recording progress events. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 | void SetProgressCallback(ProgressCallback callback); | Statement / continuation | Contributes void SetProgressCallback(ProgressCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | /** @brief Installs a callback for audio events. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 103 | void SetEventCallback(EventCallback callback); | Statement / continuation | Contributes void SetEventCallback(EventCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | /** @brief Installs a callback for service errors. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | void SetErrorCallback(ErrorCallback callback); | Statement / continuation | Contributes void SetErrorCallback(ErrorCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | /** @brief Installs a callback for Bluetooth state events. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 107 | void SetBluetoothEventCallback(BluetoothEventCallback callback); | Statement / continuation | Contributes void SetBluetoothEventCallback(BluetoothEventCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | friend class AudioPlayer; | Statement / continuation | Contributes friend class AudioPlayer; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | friend class AudioRecorder; | Statement / continuation | Contributes friend class AudioRecorder; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | friend class AudioCaptureStream; | Statement / continuation | Contributes friend class AudioCaptureStream; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | friend class AudioLocalizer; | Statement / continuation | Contributes friend class AudioLocalizer; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | enum class ServiceMethod : int32_t { | Statement / continuation | Contributes enum class ServiceMethod : int32_t { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | kRegisterClient = 0, | Configuration field | Sets kRegisterClient to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | kInitPlayer, | Statement / continuation | Contributes kInitPlayer, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | kStartPlayer, | Statement / continuation | Contributes kStartPlayer, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | kPausePlayer, | Statement / continuation | Contributes kPausePlayer, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | kStopPlayer, | Statement / continuation | Contributes kStopPlayer, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | kResetPlayer, | Statement / continuation | Contributes kResetPlayer, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | kDestroyPlayer, | Statement / continuation | Contributes kDestroyPlayer, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | kSetPlayerVolume, | Statement / continuation | Contributes kSetPlayerVolume, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | kGetPlayerInfo, | Statement / continuation | Contributes kGetPlayerInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | kSendPcmData, | Statement / continuation | Contributes kSendPcmData, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | kInitRecorder, | Statement / continuation | Contributes kInitRecorder, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | kStartRecorder, | Statement / continuation | Contributes kStartRecorder, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | kPauseRecorder, | Statement / continuation | Contributes kPauseRecorder, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | kStopRecorder, | Statement / continuation | Contributes kStopRecorder, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | kDestroyRecorder, | Statement / continuation | Contributes kDestroyRecorder, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | kGetRecorderInfo, | Statement / continuation | Contributes kGetRecorderInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | kGetDoaAngle, | Statement / continuation | Contributes kGetDoaAngle, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | kSetSystemVolume, | Statement / continuation | Contributes kSetSystemVolume, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | kGetSystemVolume, | Statement / continuation | Contributes kGetSystemVolume, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | kSetSystemMute, | Statement / continuation | Contributes kSetSystemMute, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | kGetSystemMute, | Statement / continuation | Contributes kGetSystemMute, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | kInitCaptureStream, | Statement / continuation | Contributes kInitCaptureStream, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | kStartCaptureStream, | Statement / continuation | Contributes kStartCaptureStream, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | kPauseCaptureStream, | Statement / continuation | Contributes kPauseCaptureStream, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | kStopCaptureStream, | Statement / continuation | Contributes kStopCaptureStream, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | kDestroyCaptureStream, | Statement / continuation | Contributes kDestroyCaptureStream, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | kGetCaptureStreamInfo, | Statement / continuation | Contributes kGetCaptureStreamInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | kGetDevices, | Statement / continuation | Contributes kGetDevices, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | kSetPreferredDevice, | Statement / continuation | Contributes kSetPreferredDevice, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | kStartBluetoothScan, | Statement / continuation | Contributes kStartBluetoothScan, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | kStopBluetoothScan, | Statement / continuation | Contributes kStopBluetoothScan, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | kGetBluetoothDevices, | Statement / continuation | Contributes kGetBluetoothDevices, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | kConnectBluetoothDevice, | Statement / continuation | Contributes kConnectBluetoothDevice, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | kDisconnectBluetoothDevice, | Statement / continuation | Contributes kDisconnectBluetoothDevice, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | kForgetBluetoothDevice, | Statement / continuation | Contributes kForgetBluetoothDevice, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | static_assert(static_cast&lt;int32_t&gt;(ServiceMethod::kForgetBluetoothDevice) == 34, | Statement / continuation | Contributes static_assert(static_cast&lt;int32_t&gt;(ServiceMethod::kForgetBluetoothDevice) == 34, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | "AudioManager::ServiceMethod must stay in lock-step with" | Configuration field | Sets AudioManager to :ServiceMethod must stay in lock-step with". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | " booster::audio::AudioRpcMethod (bluetooth methods occupy 29..34)"); | Statement / continuation | Contributes " booster::audio::AudioRpcMethod (bluetooth methods occupy 29..34)"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | int32_t CallService(ServiceMethod method, const Json &request, Json *response = nullptr, | Statement / continuation | Contributes int32_t CallService(ServiceMethod method, const Json &request, Json *response = nullptr, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | int64_t timeout_ms = 1000); | Statement / continuation | Contributes int64_t timeout_ms = 1000); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | int64_t AddProgressListener(ProgressCallback callback); | Statement / continuation | Contributes int64_t AddProgressListener(ProgressCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | void RemoveProgressListener(int64_t listener_id); | Statement / continuation | Contributes void RemoveProgressListener(int64_t listener_id); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | int64_t AddEventListener(EventCallback callback); | Statement / continuation | Contributes int64_t AddEventListener(EventCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | void RemoveEventListener(int64_t listener_id); | Statement / continuation | Contributes void RemoveEventListener(int64_t listener_id); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | int64_t AddErrorListener(ErrorCallback callback); | Statement / continuation | Contributes int64_t AddErrorListener(ErrorCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | void RemoveErrorListener(int64_t listener_id); | Statement / continuation | Contributes void RemoveErrorListener(int64_t listener_id); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | int64_t AddBluetoothEventListener(BluetoothEventCallback callback); | Statement / continuation | Contributes int64_t AddBluetoothEventListener(BluetoothEventCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | void RemoveBluetoothEventListener(int64_t listener_id); | Statement / continuation | Contributes void RemoveBluetoothEventListener(int64_t listener_id); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | int32_t RegisterClientLocked(); | Statement / continuation | Contributes int32_t RegisterClientLocked(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | void PrewarmRpcClientsLocked(); | Statement / continuation | Contributes void PrewarmRpcClientsLocked(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | int32_t SendRequestLocked(ServiceMethod method, Json request, Json *response, int64_t timeout_ms, | Statement / continuation | Contributes int32_t SendRequestLocked(ServiceMethod method, Json request, Json *response, int64_t timeout_ms, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | bool inject_client_meta); | Statement / continuation | Contributes bool inject_client_meta); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | std::shared_ptr&lt;booster::robot::RpcClient&gt; GetOrCreateRpcClientLocked(ServiceMethod method); | Configuration field | Sets std to :shared_ptr&lt;booster::robot::RpcClient&gt; GetOrCreateRpcClientLocked(ServiceMethod method);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | void EnsureTopicSubscribersLocked(); | Statement / continuation | Contributes void EnsureTopicSubscribersLocked(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | // Topic callbacks take a snapshot of the registered listeners before invoking any | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 177 | // user-provided code. This keeps listener dispatch stable even if callbacks add/remove | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 178 | // listeners, and avoids calling external code while holding mutex_. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 179 | void HandleProgress(const void *msg); | Statement / continuation | Contributes void HandleProgress(const void *msg); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | void HandleEvent(const void *msg); | Statement / continuation | Contributes void HandleEvent(const void *msg); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | void HandleError(const void *msg); | Statement / continuation | Contributes void HandleError(const void *msg); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | void HandleBluetoothEvent(const void *msg); | Statement / continuation | Contributes void HandleBluetoothEvent(const void *msg); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | static const char *GetRpcChannelName(ServiceMethod method); | Statement / continuation | Contributes static const char *GetRpcChannelName(ServiceMethod method); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | bool initialized_{false}; | Statement / continuation | Contributes bool initialized_{false}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | std::string client_id_; | Configuration field | Sets std to :string client_id_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | int64_t next_request_sequence_{1}; | Statement / continuation | Contributes int64_t next_request_sequence_{1}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | std::unordered_map&lt;ServiceMethod, std::shared_ptr&lt;booster::robot::RpcClient&gt;&gt; rpc_clients_; | Configuration field | Sets std to :unordered_map&lt;ServiceMethod, std::shared_ptr&lt;booster::robot::RpcClient&gt;&gt; rpc_clients_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | ProgressCallback progress_callback_; | Statement / continuation | Contributes ProgressCallback progress_callback_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | EventCallback event_callback_; | Statement / continuation | Contributes EventCallback event_callback_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | ErrorCallback error_callback_; | Statement / continuation | Contributes ErrorCallback error_callback_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | BluetoothEventCallback bluetooth_event_callback_; | Statement / continuation | Contributes BluetoothEventCallback bluetooth_event_callback_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | int64_t next_listener_id_{1}; | Statement / continuation | Contributes int64_t next_listener_id_{1}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | std::unordered_map&lt;int64_t, ProgressCallback&gt; progress_listeners_; | Configuration field | Sets std to :unordered_map&lt;int64_t, ProgressCallback&gt; progress_listeners_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | std::unordered_map&lt;int64_t, EventCallback&gt; event_listeners_; | Configuration field | Sets std to :unordered_map&lt;int64_t, EventCallback&gt; event_listeners_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | std::unordered_map&lt;int64_t, ErrorCallback&gt; error_listeners_; | Configuration field | Sets std to :unordered_map&lt;int64_t, ErrorCallback&gt; error_listeners_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | std::unordered_map&lt;int64_t, BluetoothEventCallback&gt; bluetooth_event_listeners_; | Configuration field | Sets std to :unordered_map&lt;int64_t, BluetoothEventCallback&gt; bluetooth_event_listeners_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | std::shared_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_msgs::audio::AudioProgressTopic&gt;&gt; | Configuration field | Sets std to :shared_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_msgs::audio::AudioProgressTopic&gt;&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | progress_subscriber_; | Statement / continuation | Contributes progress_subscriber_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | std::shared_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_msgs::audio::AudioEventTopic&gt;&gt; | Configuration field | Sets std to :shared_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_msgs::audio::AudioEventTopic&gt;&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | event_subscriber_; | Statement / continuation | Contributes event_subscriber_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | std::shared_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_msgs::audio::AudioErrorTopic&gt;&gt; | Configuration field | Sets std to :shared_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_msgs::audio::AudioErrorTopic&gt;&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | error_subscriber_; | Statement / continuation | Contributes error_subscriber_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | std::shared_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_msgs::audio::BluetoothEventTopic&gt;&gt; | Configuration field | Sets std to :shared_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_msgs::audio::BluetoothEventTopic&gt;&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | bluetooth_event_subscriber_; | Statement / continuation | Contributes bluetooth_event_subscriber_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | } // namespace audio | Statement / continuation | Contributes } // namespace audio to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | } // namespace robot | Statement / continuation | Contributes } // namespace robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | } // namespace booster | Statement / continuation | Contributes } // namespace booster to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | ---------------- audio_player.h ---------------- | Statement / continuation | Contributes ---------------- audio_player.h ---------------- to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | #include &lt;cstddef&gt; | Preprocessor directive | Applies #include &lt;cstddef&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 218 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 219 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 220 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | #include &lt;booster/robot/audio/audio_types.h&gt; | Preprocessor directive | Applies #include &lt;booster/robot/audio/audio_types.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | namespace audio { | Statement / continuation | Contributes namespace audio { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | class AudioManager; | Statement / continuation | Contributes class AudioManager; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 231 | * @brief Controls one playback session through AudioManager. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 232 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 233 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 234 | class AudioPlayer { | Statement / continuation | Contributes class AudioPlayer { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | /** @brief Creates a player associated with @p audio_manager. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 237 | explicit AudioPlayer(AudioManager &audio_manager); | Statement / continuation | Contributes explicit AudioPlayer(AudioManager &audio_manager); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | ~AudioPlayer(); | Statement / continuation | Contributes ~AudioPlayer(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | AudioPlayer(const AudioPlayer &) = delete; | Statement / continuation | Contributes AudioPlayer(const AudioPlayer &) = delete; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | AudioPlayer &operator=(const AudioPlayer &) = delete; | Statement / continuation | Contributes AudioPlayer &operator=(const AudioPlayer &) = delete; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | /** @brief Initializes the source and format. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 244 | int32_t Init(const PlayerInitOptions &options); | Statement / continuation | Contributes int32_t Init(const PlayerInitOptions &options); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | /** @brief Starts or resumes playback. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 246 | int32_t Start(); | Statement / continuation | Contributes int32_t Start(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 247 | /** @brief Pauses playback. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 248 | int32_t Pause(); | Statement / continuation | Contributes int32_t Pause(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 | /** @brief Stops playback and resets the play cursor. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 250 | int32_t Stop(); | Statement / continuation | Contributes int32_t Stop(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | /** @brief Resets a stopped/completed player for reuse. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 252 | int32_t Reset(); | Statement / continuation | Contributes int32_t Reset(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 | /** @brief Destroys the service-side session. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 254 | int32_t Destroy(); | Statement / continuation | Contributes int32_t Destroy(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | /** @brief Alias for Destroy(), retained for lifecycle compatibility. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 256 | int32_t Release(); | Statement / continuation | Contributes int32_t Release(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 | /** @brief Sets the session volume. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 259 | int32_t SetVolume(float volume); | Statement / continuation | Contributes int32_t SetVolume(float volume); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | /** @brief Selects an output endpoint by AudioDeviceInfo::device_id. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 261 | int32_t SetPreferredDevice(const std::string &device_id); | Statement / continuation | Contributes int32_t SetPreferredDevice(const std::string &device_id); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | /** @brief Reads the cached playback information. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 263 | int32_t GetInfo(PlayerInfo *out) const; | Statement / continuation | Contributes int32_t GetInfo(PlayerInfo *out) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | /** @brief Appends PCM bytes when source_type is kPcmStream. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 265 | int32_t PushPcmStream(const uint8_t *data, size_t size); | Statement / continuation | Contributes int32_t PushPcmStream(const uint8_t *data, size_t size); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 267 | /** @brief Returns the service session identifier. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 268 | int64_t GetSessionId() const; | Statement / continuation | Contributes int64_t GetSessionId() const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | /** @brief Returns the most recently observed state without an RPC. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 270 | PlayerState GetCachedState() const; | Statement / continuation | Contributes PlayerState GetCachedState() const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | /** @brief Registers a state-change callback. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 273 | void SetStateCallback(PlayerStateCallback callback); | Statement / continuation | Contributes void SetStateCallback(PlayerStateCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | /** @brief Registers a progress callback. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 275 | void SetProgressCallback(PlayerProgressCallback callback); | Statement / continuation | Contributes void SetProgressCallback(PlayerProgressCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | /** @brief Registers a completion callback. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 277 | void SetCompletionCallback(PlayerCompletionCallback callback); | Statement / continuation | Contributes void SetCompletionCallback(PlayerCompletionCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | /** @brief Registers an error callback. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 279 | void SetErrorCallback(PlayerErrorCallback callback); | Statement / continuation | Contributes void SetErrorCallback(PlayerErrorCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | struct StateData; | Statement / continuation | Contributes struct StateData; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | void EnsureTopicListenersRegistered(); | Statement / continuation | Contributes void EnsureTopicListenersRegistered(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | static PlayerState ParsePlayerState(int32_t raw_state); | Statement / continuation | Contributes static PlayerState ParsePlayerState(int32_t raw_state); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 | AudioManager *audio_manager_{nullptr}; | Statement / continuation | Contributes AudioManager *audio_manager_{nullptr}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | int64_t progress_listener_id_{0}; | Statement / continuation | Contributes int64_t progress_listener_id_{0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | int64_t error_listener_id_{0}; | Statement / continuation | Contributes int64_t error_listener_id_{0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | std::shared_ptr&lt;StateData&gt; state_; | Configuration field | Sets std to :shared_ptr&lt;StateData&gt; state_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 | } // namespace audio | Statement / continuation | Contributes } // namespace audio to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 295 | } // namespace robot | Statement / continuation | Contributes } // namespace robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | } // namespace booster | Statement / continuation | Contributes } // namespace booster to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 | ---------------- audio_recorder.h ---------------- | Statement / continuation | Contributes ---------------- audio_recorder.h ---------------- to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 302 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 303 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 304 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 305 | #include &lt;booster/robot/audio/audio_types.h&gt; | Preprocessor directive | Applies #include &lt;booster/robot/audio/audio_types.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 306 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 307 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 308 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 | namespace audio { | Statement / continuation | Contributes namespace audio { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 311 | class AudioManager; | Statement / continuation | Contributes class AudioManager; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 313 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 314 | * @brief Controls one recording session through AudioManager. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 315 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 316 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 317 | class AudioRecorder { | Statement / continuation | Contributes class AudioRecorder { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | /** @brief Creates a recorder associated with @p audio_manager. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 320 | explicit AudioRecorder(AudioManager &audio_manager); | Statement / continuation | Contributes explicit AudioRecorder(AudioManager &audio_manager); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | ~AudioRecorder(); | Statement / continuation | Contributes ~AudioRecorder(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | AudioRecorder(const AudioRecorder &) = delete; | Statement / continuation | Contributes AudioRecorder(const AudioRecorder &) = delete; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | AudioRecorder &operator=(const AudioRecorder &) = delete; | Statement / continuation | Contributes AudioRecorder &operator=(const AudioRecorder &) = delete; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 | /** @brief Initializes output path and PCM format. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 327 | int32_t Init(const RecorderInitOptions &options); | Statement / continuation | Contributes int32_t Init(const RecorderInitOptions &options); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 | /** @brief Starts or resumes recording. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 329 | int32_t Start(); | Statement / continuation | Contributes int32_t Start(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | /** @brief Pauses recording. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 331 | int32_t Pause(); | Statement / continuation | Contributes int32_t Pause(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | /** @brief Stops recording and finalizes the output. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 333 | int32_t Stop(); | Statement / continuation | Contributes int32_t Stop(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 334 | /** @brief Destroys the service-side recording session. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 335 | int32_t Destroy(); | Statement / continuation | Contributes int32_t Destroy(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | /** @brief Alias for Destroy(), retained for lifecycle compatibility. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 337 | int32_t Release(); | Statement / continuation | Contributes int32_t Release(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 338 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 339 | int32_t GetInfo(RecorderInfo *out) const; | Statement / continuation | Contributes int32_t GetInfo(RecorderInfo *out) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 340 | /** @brief Selects an input endpoint by AudioDeviceInfo::device_id. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 341 | int32_t SetPreferredDevice(const std::string &device_id); | Statement / continuation | Contributes int32_t SetPreferredDevice(const std::string &device_id); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 | /** @brief Reads cached recording information. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 343 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 344 | /** @brief Returns the service session identifier. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 345 | int64_t GetSessionId() const; | Statement / continuation | Contributes int64_t GetSessionId() const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 | /** @brief Returns the most recently observed state without an RPC. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 347 | RecorderState GetCachedState() const; | Statement / continuation | Contributes RecorderState GetCachedState() const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 | /** @brief Registers a state-change callback. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 350 | void SetStateCallback(RecorderStateCallback callback); | Statement / continuation | Contributes void SetStateCallback(RecorderStateCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 351 | /** @brief Registers a progress callback. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 352 | void SetProgressCallback(RecorderProgressCallback callback); | Statement / continuation | Contributes void SetProgressCallback(RecorderProgressCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 353 | /** @brief Registers an error callback. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 354 | void SetErrorCallback(RecorderErrorCallback callback); | Statement / continuation | Contributes void SetErrorCallback(RecorderErrorCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 355 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 356 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 357 | struct StateData; | Statement / continuation | Contributes struct StateData; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 358 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 359 | void EnsureTopicListenersRegistered(); | Statement / continuation | Contributes void EnsureTopicListenersRegistered(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 360 | int32_t WaitForCachedState( | Statement / continuation | Contributes int32_t WaitForCachedState( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 361 | RecorderState expected_state, | Statement / continuation | Contributes RecorderState expected_state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 362 | int attempts = 10, | Statement / continuation | Contributes int attempts = 10, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 363 | int64_t poll_interval_ms = 200) const; | Statement / continuation | Contributes int64_t poll_interval_ms = 200) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | static RecorderState ParseRecorderState(int32_t raw_state); | Statement / continuation | Contributes static RecorderState ParseRecorderState(int32_t raw_state); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 366 | AudioManager *audio_manager_{nullptr}; | Statement / continuation | Contributes AudioManager *audio_manager_{nullptr}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 | int64_t progress_listener_id_{0}; | Statement / continuation | Contributes int64_t progress_listener_id_{0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 368 | int64_t error_listener_id_{0}; | Statement / continuation | Contributes int64_t error_listener_id_{0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 369 | std::shared_ptr&lt;StateData&gt; state_; | Configuration field | Sets std to :shared_ptr&lt;StateData&gt; state_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 371 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 372 | } // namespace audio | Statement / continuation | Contributes } // namespace audio to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 373 | } // namespace robot | Statement / continuation | Contributes } // namespace robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 374 | } // namespace booster | Statement / continuation | Contributes } // namespace booster to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 375 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 376 | ---------------- audio_localizer.h ---------------- | Statement / continuation | Contributes ---------------- audio_localizer.h ---------------- to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 377 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 378 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 379 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 380 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 381 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 382 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 383 | namespace audio { | Statement / continuation | Contributes namespace audio { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 384 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 385 | class AudioManager; | Statement / continuation | Contributes class AudioManager; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 386 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 387 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 388 | * @brief Provides microphone direction-of-arrival (DOA) estimates. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 389 | * @note Supported only when the robot has a compatible microphone array and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 390 | * localizer backend; otherwise the service returns kAudioErrNotSupported. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 391 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 392 | class AudioLocalizer { | Statement / continuation | Contributes class AudioLocalizer { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 393 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 394 | /** @brief Creates a localizer associated with @p audio_manager. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 395 | explicit AudioLocalizer(AudioManager &audio_manager); | Statement / continuation | Contributes explicit AudioLocalizer(AudioManager &audio_manager); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 396 | ~AudioLocalizer(); | Statement / continuation | Contributes ~AudioLocalizer(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 397 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 398 | /** @brief Gets the current DOA angle in degrees. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 399 | int32_t GetDoaAngle(int *angle_deg) const; | Statement / continuation | Contributes int32_t GetDoaAngle(int *angle_deg) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 400 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 401 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 402 | AudioManager *audio_manager_{nullptr}; | Statement / continuation | Contributes AudioManager *audio_manager_{nullptr}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 403 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 404 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 405 | } // namespace audio | Statement / continuation | Contributes } // namespace audio to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 406 | } // namespace robot | Statement / continuation | Contributes } // namespace robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 407 | } // namespace booster | Statement / continuation | Contributes } // namespace booster to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 408 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 409 | ---------------- audio_capture_stream.h ---------------- | Statement / continuation | Contributes ---------------- audio_capture_stream.h ---------------- to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 410 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 411 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 412 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 413 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 414 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 415 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 416 | #include &lt;booster/robot/audio/audio_types.h&gt; | Preprocessor directive | Applies #include &lt;booster/robot/audio/audio_types.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 417 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 418 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 419 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 420 | namespace audio { | Statement / continuation | Contributes namespace audio { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 421 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 422 | class AudioManager; | Statement / continuation | Contributes class AudioManager; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 423 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 424 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 425 | * @brief Streams microphone PCM frames through callbacks. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 426 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 427 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 428 | * @note Requires the capture backend. NAEC output is hardware/backend | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 429 | * dependent and may return kAudioErrNotSupported. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 430 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 431 | class AudioCaptureStream { | Statement / continuation | Contributes class AudioCaptureStream { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 432 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 433 | /** @brief Creates a capture stream associated with @p audio_manager. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 434 | explicit AudioCaptureStream(AudioManager &audio_manager); | Statement / continuation | Contributes explicit AudioCaptureStream(AudioManager &audio_manager); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 435 | ~AudioCaptureStream(); | Statement / continuation | Contributes ~AudioCaptureStream(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 436 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 437 | AudioCaptureStream(const AudioCaptureStream &) = delete; | Statement / continuation | Contributes AudioCaptureStream(const AudioCaptureStream &) = delete; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 438 | AudioCaptureStream &operator=(const AudioCaptureStream &) = delete; | Statement / continuation | Contributes AudioCaptureStream &operator=(const AudioCaptureStream &) = delete; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 439 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 440 | /** @brief Negotiates requested raw/NAEC streams and formats. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 441 | int32_t Init(const AudioCaptureStreamOptions &options); | Statement / continuation | Contributes int32_t Init(const AudioCaptureStreamOptions &options); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 442 | /** @brief Starts frame delivery. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 443 | int32_t Start(); | Statement / continuation | Contributes int32_t Start(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 444 | /** @brief Pauses frame delivery. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 445 | int32_t Pause(); | Statement / continuation | Contributes int32_t Pause(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 446 | /** @brief Stops frame delivery. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 447 | int32_t Stop(); | Statement / continuation | Contributes int32_t Stop(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 448 | /** @brief Destroys the service-side stream. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 449 | int32_t Destroy(); | Statement / continuation | Contributes int32_t Destroy(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 450 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 451 | /** @brief Reads negotiated formats and counters. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 452 | int32_t GetInfo(AudioCaptureStreamInfo *out) const; | Statement / continuation | Contributes int32_t GetInfo(AudioCaptureStreamInfo *out) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 453 | /** @brief Selects an input endpoint by device identifier. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 454 | int32_t SetPreferredDevice(const std::string &device_id); | Statement / continuation | Contributes int32_t SetPreferredDevice(const std::string &device_id); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 455 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 456 | /** @brief Returns the service session identifier. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 457 | int64_t GetSessionId() const; | Statement / continuation | Contributes int64_t GetSessionId() const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 458 | /** @brief Returns the most recently observed stream state. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 459 | AudioCaptureStreamState GetCachedState() const; | Statement / continuation | Contributes AudioCaptureStreamState GetCachedState() const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 460 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 461 | /** @brief Registers a callback invoked for each captured frame. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 462 | void SetFrameCallback(AudioCaptureFrameCallback callback); | Statement / continuation | Contributes void SetFrameCallback(AudioCaptureFrameCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 463 | /** @brief Registers a state-change callback. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 464 | void SetStateCallback(AudioCaptureStreamStateCallback callback); | Statement / continuation | Contributes void SetStateCallback(AudioCaptureStreamStateCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 465 | /** @brief Registers an error callback. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 466 | void SetErrorCallback(AudioCaptureStreamErrorCallback callback); | Statement / continuation | Contributes void SetErrorCallback(AudioCaptureStreamErrorCallback callback); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 467 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 468 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 469 | struct StateData; | Statement / continuation | Contributes struct StateData; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 470 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 471 | void EnsureErrorListenerRegistered(); | Statement / continuation | Contributes void EnsureErrorListenerRegistered(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 472 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 473 | static AudioCaptureStreamState ParseCaptureStreamState(int32_t raw_state); | Statement / continuation | Contributes static AudioCaptureStreamState ParseCaptureStreamState(int32_t raw_state); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 474 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 475 | AudioManager *audio_manager_{nullptr}; | Statement / continuation | Contributes AudioManager *audio_manager_{nullptr}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 476 | int64_t error_listener_id_{0}; | Statement / continuation | Contributes int64_t error_listener_id_{0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 477 | std::shared_ptr&lt;StateData&gt; state_; | Configuration field | Sets std to :shared_ptr&lt;StateData&gt; state_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 478 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 479 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 480 | } // namespace audio | Statement / continuation | Contributes } // namespace audio to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 481 | } // namespace robot | Statement / continuation | Contributes } // namespace robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 482 | } // namespace booster | Statement / continuation | Contributes } // namespace booster to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-bcc31e36ba22a4"></a>

#### 10.747 Booster_T2/docs/section05/b1_7dof_arm_sdk_example.txt

- Package and format — · text · hardware-facing or SDK; inspect gates. 143 lines.
- Role b1 7dof arm sdk example — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  #include <array>
    2  #include <chrono>
    3  #include <iostream>
    4  #include <thread>
    5  
    6  
    7  #include <booster/idl/b1/LowCmd.h>
    8  #include <booster/idl/b1/MotorCmd.h>
    9  #include <booster/robot/channel/channel_publisher.hpp>
   10  #include <booster/robot/b1/b1_api_const.hpp>
   11  
   12  static const std::string kTopicArmSDK = "rt/joint_ctrl";
   13  
   14  int main(int argc, char const *argv[]) {
   15    if (argc < 2) {
   16      std::cout << "Usage: " << argv[0] << " networkInterface" << std::endl;
   17      exit(-1);
   18    }
   19  
   20    booster::robot::ChannelFactory::Instance()->Init(0, argv[1]);
   21  
   22    booster::robot::ChannelPublisherPtr< booster_interface::msg::LowCmd>
   23        arm_sdk_publisher;
   24    booster_interface::msg::LowCmd msg;
   25  
   26    arm_sdk_publisher.reset(
   27        new booster::robot::ChannelPublisher<booster_interface::msg::LowCmd>(
   28            kTopicArmSDK));
   29    arm_sdk_publisher->InitChannel();
   30  
   31    std::array<booster::robot::b1::JointIndexWith7DofArm, 14> arm_joints = {
   32        booster::robot::b1::JointIndexWith7DofArm::kLeftShoulderPitch,  booster::robot::b1::JointIndexWith7DofArm::kLeftShoulderRoll,
   33        booster::robot::b1::JointIndexWith7DofArm::kLeftElbowPitch,    booster::robot::b1::JointIndexWith7DofArm::kLeftElbowYaw,
   34        booster::robot::b1::JointIndexWith7DofArm::kLeftWristPitch,    booster::robot::b1::JointIndexWith7DofArm::kLeftWristYaw,
   35        booster::robot::b1::JointIndexWith7DofArm::kLeftHandRoll,
   36        booster::robot::b1::JointIndexWith7DofArm::kRightShoulderPitch, booster::robot::b1::JointIndexWith7DofArm::kRightShoulderRoll,
   37        booster::robot::b1::JointIndexWith7DofArm::kRightElbowPitch,   booster::robot::b1::JointIndexWith7DofArm::kRightElbowYaw,
   38        booster::robot::b1::JointIndexWith7DofArm::kRightWristPitch,   booster::robot::b1::JointIndexWith7DofArm::kRightWristYaw,
   39        booster::robot::b1::JointIndexWith7DofArm::kRightHandRoll
   40        };
   41  
   42    // init control params
   43    float weight = 0.f;
   44    float weight_rate = 0.2f;
   45  
   46    float kp = 55.f;
   47    float kd = 1.5f;
   48    float dq = 0.f;
   49    float tau_ff = 0.f;
   50  
   51    float control_dt = 0.02f;
   52    float max_joint_velocity = 0.5f;
   53  
   54    float weight_margin = weight_rate * control_dt;
   55    float max_joint_delta = max_joint_velocity * control_dt;
   56    auto sleep_time =
   57        std::chrono::milliseconds(static_cast<int>(control_dt / 0.001f));
   58  
   59    std::array<float, 14> init_pos{};
   60  
   61    std::array<float, 14> target_pos = {0.25f, -1.4,  0.0, -0.5, 0, 0, 0,
   62                                       0.25f, 1.4, 0.f, 0.5, 0, 0, 0};
   63  
   64    // wait for init
   65    std::cout << "Press ENTER to init arms ...";
   66    std::cin.get();
   67  
   68    // set init pos
   69    std::cout << "Initailizing arms ...";
   70    float init_time = 5.0f;
   71    int init_time_steps = static_cast<int>(init_time / control_dt);
   72  
   73    for (size_t i = 0; i < booster::robot::b1::kJointCnt7DofArm; i++) {
   74        booster_interface::msg::MotorCmd motor_cmd;
   75        msg.motor_cmd().push_back(motor_cmd);
   76    }
   77  
   78    // init joints
   79    for (int i = 0; i < init_time_steps; ++i) {
   80      // increase weight
   81      weight += weight_margin;
   82      weight = std::clamp(weight, 0.f, 0.5f);
   83      std::cout << weight << std::endl;
   84  
   85      // set control joints
   86      for (int j = 0; j < init_pos.size(); ++j) {
   87        msg.motor_cmd().at(int(arm_joints.at(j))).q(init_pos.at(j));
   88        msg.motor_cmd().at(int(arm_joints.at(j))).dq(dq);
   89        msg.motor_cmd().at(int(arm_joints.at(j))).kp(kp);
   90        msg.motor_cmd().at(int(arm_joints.at(j))).kd(kd);
   91        msg.motor_cmd().at(int(arm_joints.at(j))).tau(tau_ff);
   92        msg.motor_cmd().at(int(arm_joints.at(j))).weight(weight);
   93      }
   94  
   95      // send dds msg
   96      arm_sdk_publisher->Write(&msg);
   97  
   98      // sleep
   99      std::this_thread::sleep_for(sleep_time);
  100    }
  101  
  102    std::cout << "Done!" << std::endl;
  103  
  104    // wait for control
  105    std::cout << "Press ENTER to start arm ctrl ..." << std::endl;
  106    std::cin.get();
  107  
  108    // start control
  109    std::cout << "Start arm ctrl!" << std::endl;
  110    float period = 10.f;
  111    int num_time_steps = static_cast<int>(period / control_dt);
  112  
  113    std::array<float, 14> current_jpos_des{};
  114  
  115    // lift arms up
  116    for (int i = 0; i < num_time_steps; ++i) {
  117      // update jpos des
  118      for (int j = 0; j < init_pos.size(); ++j) {
  119        current_jpos_des.at(j) +=
  120            std::clamp(target_pos.at(j) - current_jpos_des.at(j),
  121                       -max_joint_delta, max_joint_delta);
  122      }
  123  
  124      // set control joints
  125      for (int j = 0; j < init_pos.size(); ++j) {
  126        msg.motor_cmd().at(int(arm_joints.at(j))).q(current_jpos_des.at(j));
  127        msg.motor_cmd().at(int(arm_joints.at(j))).dq(dq);
  128        msg.motor_cmd().at(int(arm_joints.at(j))).kp(kp);
  129        msg.motor_cmd().at(int(arm_joints.at(j))).kd(kd);
  130        msg.motor_cmd().at(int(arm_joints.at(j))).tau(tau_ff);
  131      }
  132  
  133      // send dds msg
  134      arm_sdk_publisher->Write(&msg);
  135  
  136      // sleep
  137      std::this_thread::sleep_for(sleep_time);
  138    }
  139  
  140    std::cout << "Done!" << std::endl;
  141  
  142    return 0;
  143  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;array&gt; | Preprocessor directive | Applies #include &lt;array&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;chrono&gt; | Preprocessor directive | Applies #include &lt;chrono&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;thread&gt; | Preprocessor directive | Applies #include &lt;thread&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | #include &lt;booster/idl/b1/LowCmd.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/b1/LowCmd.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;booster/idl/b1/MotorCmd.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/b1/MotorCmd.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include &lt;booster/robot/channel/channel_publisher.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_publisher.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 | #include &lt;booster/robot/b1/b1_api_const.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_api_const.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | static const std::string kTopicArmSDK = "rt/joint_ctrl"; | Statement / continuation | Contributes static const std::string kTopicArmSDK = "rt/joint_ctrl"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | int main(int argc, char const *argv[]) { | Statement / continuation | Contributes int main(int argc, char const *argv[]) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | if (argc &lt; 2) { | Statement / continuation | Contributes if (argc &lt; 2) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | std::cout &lt;&lt; "Usage: " &lt;&lt; argv[0] &lt;&lt; " networkInterface" &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Usage: " &lt;&lt; argv[0] &lt;&lt; " networkInterface" &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | exit(-1); | Statement / continuation | Contributes exit(-1); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | booster::robot::ChannelFactory::Instance()-&gt;Init(0, argv[1]); | Configuration field | Sets booster to :robot::ChannelFactory::Instance()-&gt;Init(0, argv[1]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | booster::robot::ChannelPublisherPtr&lt; booster_interface::msg::LowCmd&gt; | Configuration field | Sets booster to :robot::ChannelPublisherPtr&lt; booster_interface::msg::LowCmd&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | arm_sdk_publisher; | Statement / continuation | Contributes arm_sdk_publisher; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | booster_interface::msg::LowCmd msg; | Configuration field | Sets booster_interface to :msg::LowCmd msg;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | arm_sdk_publisher.reset( | Statement / continuation | Contributes arm_sdk_publisher.reset( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | new booster::robot::ChannelPublisher&lt;booster_interface::msg::LowCmd&gt;( | Statement / continuation | Contributes new booster::robot::ChannelPublisher&lt;booster_interface::msg::LowCmd&gt;( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | kTopicArmSDK)); | Statement / continuation | Contributes kTopicArmSDK)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | arm_sdk_publisher-&gt;InitChannel(); | Statement / continuation | Contributes arm_sdk_publisher-&gt;InitChannel(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | std::array&lt;booster::robot::b1::JointIndexWith7DofArm, 14&gt; arm_joints = { | Configuration field | Sets std to :array&lt;booster::robot::b1::JointIndexWith7DofArm, 14&gt; arm_joints = {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | booster::robot::b1::JointIndexWith7DofArm::kLeftShoulderPitch,  booster::robot::b1::JointIndexWith7DofArm::kLeftShoulderRoll, | Configuration field | Sets booster to :robot::b1::JointIndexWith7DofArm::kLeftShoulderPitch, booster::robot::b1::JointIndexWith7DofArm::kLeftShoulderRoll,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | booster::robot::b1::JointIndexWith7DofArm::kLeftElbowPitch,    booster::robot::b1::JointIndexWith7DofArm::kLeftElbowYaw, | Configuration field | Sets booster to :robot::b1::JointIndexWith7DofArm::kLeftElbowPitch, booster::robot::b1::JointIndexWith7DofArm::kLeftElbowYaw,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | booster::robot::b1::JointIndexWith7DofArm::kLeftWristPitch,    booster::robot::b1::JointIndexWith7DofArm::kLeftWristYaw, | Configuration field | Sets booster to :robot::b1::JointIndexWith7DofArm::kLeftWristPitch, booster::robot::b1::JointIndexWith7DofArm::kLeftWristYaw,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | booster::robot::b1::JointIndexWith7DofArm::kLeftHandRoll, | Configuration field | Sets booster to :robot::b1::JointIndexWith7DofArm::kLeftHandRoll,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | booster::robot::b1::JointIndexWith7DofArm::kRightShoulderPitch, booster::robot::b1::JointIndexWith7DofArm::kRightShoulderRoll, | Configuration field | Sets booster to :robot::b1::JointIndexWith7DofArm::kRightShoulderPitch, booster::robot::b1::JointIndexWith7DofArm::kRightShoulderRoll,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | booster::robot::b1::JointIndexWith7DofArm::kRightElbowPitch,   booster::robot::b1::JointIndexWith7DofArm::kRightElbowYaw, | Configuration field | Sets booster to :robot::b1::JointIndexWith7DofArm::kRightElbowPitch, booster::robot::b1::JointIndexWith7DofArm::kRightElbowYaw,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | booster::robot::b1::JointIndexWith7DofArm::kRightWristPitch,   booster::robot::b1::JointIndexWith7DofArm::kRightWristYaw, | Configuration field | Sets booster to :robot::b1::JointIndexWith7DofArm::kRightWristPitch, booster::robot::b1::JointIndexWith7DofArm::kRightWristYaw,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | booster::robot::b1::JointIndexWith7DofArm::kRightHandRoll | Configuration field | Sets booster to :robot::b1::JointIndexWith7DofArm::kRightHandRoll. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | // init control params | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | float weight = 0.f; | Statement / continuation | Contributes float weight = 0.f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | float weight_rate = 0.2f; | Statement / continuation | Contributes float weight_rate = 0.2f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | float kp = 55.f; | Statement / continuation | Contributes float kp = 55.f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | float kd = 1.5f; | Statement / continuation | Contributes float kd = 1.5f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | float dq = 0.f; | Statement / continuation | Contributes float dq = 0.f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | float tau_ff = 0.f; | Statement / continuation | Contributes float tau_ff = 0.f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | float control_dt = 0.02f; | Statement / continuation | Contributes float control_dt = 0.02f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | float max_joint_velocity = 0.5f; | Statement / continuation | Contributes float max_joint_velocity = 0.5f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | float weight_margin = weight_rate * control_dt; | Statement / continuation | Contributes float weight_margin = weight_rate * control_dt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | float max_joint_delta = max_joint_velocity * control_dt; | Statement / continuation | Contributes float max_joint_delta = max_joint_velocity * control_dt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | auto sleep_time = | Statement / continuation | Contributes auto sleep_time = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | std::chrono::milliseconds(static_cast&lt;int&gt;(control_dt / 0.001f)); | Configuration field | Sets std to :chrono::milliseconds(static_cast&lt;int&gt;(control_dt / 0.001f));. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | std::array&lt;float, 14&gt; init_pos{}; | Configuration field | Sets std to :array&lt;float, 14&gt; init_pos{};. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | std::array&lt;float, 14&gt; target_pos = {0.25f, -1.4,  0.0, -0.5, 0, 0, 0, | Configuration field | Sets std to :array&lt;float, 14&gt; target_pos = {0.25f, -1.4, 0.0, -0.5, 0, 0, 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | 0.25f, 1.4, 0.f, 0.5, 0, 0, 0}; | Statement / continuation | Contributes 0.25f, 1.4, 0.f, 0.5, 0, 0, 0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | // wait for init | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | std::cout &lt;&lt; "Press ENTER to init arms ..."; | Configuration field | Sets std to :cout &lt;&lt; "Press ENTER to init arms ...";. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | std::cin.get(); | Configuration field | Sets std to :cin.get();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | // set init pos | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 | std::cout &lt;&lt; "Initailizing arms ..."; | Configuration field | Sets std to :cout &lt;&lt; "Initailizing arms ...";. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | float init_time = 5.0f; | Statement / continuation | Contributes float init_time = 5.0f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | int init_time_steps = static_cast&lt;int&gt;(init_time / control_dt); | Statement / continuation | Contributes int init_time_steps = static_cast&lt;int&gt;(init_time / control_dt); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | for (size_t i = 0; i &lt; booster::robot::b1::kJointCnt7DofArm; i++) { | Statement / continuation | Contributes for (size_t i = 0; i &lt; booster::robot::b1::kJointCnt7DofArm; i++) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | booster_interface::msg::MotorCmd motor_cmd; | Configuration field | Sets booster_interface to :msg::MotorCmd motor_cmd;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | msg.motor_cmd().push_back(motor_cmd); | Statement / continuation | Contributes msg.motor_cmd().push_back(motor_cmd); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | // init joints | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 79 | for (int i = 0; i &lt; init_time_steps; ++i) { | Statement / continuation | Contributes for (int i = 0; i &lt; init_time_steps; ++i) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | // increase weight | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | weight += weight_margin; | Statement / continuation | Contributes weight += weight_margin; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | weight = std::clamp(weight, 0.f, 0.5f); | Configuration field | Sets weight to std::clamp(weight, 0.f, 0.5f);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | std::cout &lt;&lt; weight &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; weight &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | // set control joints | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | for (int j = 0; j &lt; init_pos.size(); ++j) { | Statement / continuation | Contributes for (int j = 0; j &lt; init_pos.size(); ++j) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | msg.motor_cmd().at(int(arm_joints.at(j))).q(init_pos.at(j)); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).q(init_pos.at(j)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | msg.motor_cmd().at(int(arm_joints.at(j))).dq(dq); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).dq(dq); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | msg.motor_cmd().at(int(arm_joints.at(j))).kp(kp); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).kp(kp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | msg.motor_cmd().at(int(arm_joints.at(j))).kd(kd); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).kd(kd); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | msg.motor_cmd().at(int(arm_joints.at(j))).tau(tau_ff); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).tau(tau_ff); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | msg.motor_cmd().at(int(arm_joints.at(j))).weight(weight); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).weight(weight); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | // send dds msg | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 96 | arm_sdk_publisher-&gt;Write(&msg); | Statement / continuation | Contributes arm_sdk_publisher-&gt;Write(&msg); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | // sleep | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 | std::this_thread::sleep_for(sleep_time); | Configuration field | Sets std to :this_thread::sleep_for(sleep_time);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | std::cout &lt;&lt; "Done!" &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Done!" &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | // wait for control | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | std::cout &lt;&lt; "Press ENTER to start arm ctrl ..." &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Press ENTER to start arm ctrl ..." &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | std::cin.get(); | Configuration field | Sets std to :cin.get();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | // start control | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 109 | std::cout &lt;&lt; "Start arm ctrl!" &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Start arm ctrl!" &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | float period = 10.f; | Statement / continuation | Contributes float period = 10.f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | int num_time_steps = static_cast&lt;int&gt;(period / control_dt); | Statement / continuation | Contributes int num_time_steps = static_cast&lt;int&gt;(period / control_dt); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | std::array&lt;float, 14&gt; current_jpos_des{}; | Configuration field | Sets std to :array&lt;float, 14&gt; current_jpos_des{};. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | // lift arms up | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 116 | for (int i = 0; i &lt; num_time_steps; ++i) { | Statement / continuation | Contributes for (int i = 0; i &lt; num_time_steps; ++i) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | // update jpos des | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | for (int j = 0; j &lt; init_pos.size(); ++j) { | Statement / continuation | Contributes for (int j = 0; j &lt; init_pos.size(); ++j) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | current_jpos_des.at(j) += | Statement / continuation | Contributes current_jpos_des.at(j) += to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | std::clamp(target_pos.at(j) - current_jpos_des.at(j), | Configuration field | Sets std to :clamp(target_pos.at(j) - current_jpos_des.at(j),. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | -max_joint_delta, max_joint_delta); | Statement / continuation | Contributes -max_joint_delta, max_joint_delta); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | // set control joints | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 | for (int j = 0; j &lt; init_pos.size(); ++j) { | Statement / continuation | Contributes for (int j = 0; j &lt; init_pos.size(); ++j) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | msg.motor_cmd().at(int(arm_joints.at(j))).q(current_jpos_des.at(j)); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).q(current_jpos_des.at(j)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | msg.motor_cmd().at(int(arm_joints.at(j))).dq(dq); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).dq(dq); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | msg.motor_cmd().at(int(arm_joints.at(j))).kp(kp); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).kp(kp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | msg.motor_cmd().at(int(arm_joints.at(j))).kd(kd); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).kd(kd); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | msg.motor_cmd().at(int(arm_joints.at(j))).tau(tau_ff); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).tau(tau_ff); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | // send dds msg | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 134 | arm_sdk_publisher-&gt;Write(&msg); | Statement / continuation | Contributes arm_sdk_publisher-&gt;Write(&msg); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | // sleep | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 137 | std::this_thread::sleep_for(sleep_time); | Configuration field | Sets std to :this_thread::sleep_for(sleep_time);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | std::cout &lt;&lt; "Done!" &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Done!" &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | return 0; | Statement / continuation | Contributes return 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-3a8422f6355c0b"></a>

#### 10.748 Booster_T2/docs/section05/b1_api_const.txt

- Package and format — · text · mode depends on caller. 260 lines.
- Role b1 api const — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  #ifndef BOOSTER_ROBOTICS_SDK_B1_API_CONST_HPP
    2  #define BOOSTER_ROBOTICS_SDK_B1_API_CONST_HPP
    3  
    4  #include <string>
    5  
    6  namespace booster {
    7  namespace robot {
    8  namespace b1 {
    9  
   10  /**
   11   * @file b1_api_const.hpp
   12   * @brief Topic names, joint layouts, and small command enums for B1 robots.
   13   *
   14   * The low-level joint arrays are model-specific and must be paired with the
   15   * matching joint-count constant. Sending a command with the wrong layout can
   16   * address the wrong actuator or cause the robot to reject the message.
   17   *
   18   * @par Joint layouts
   19   * | Robot model | Joint enum | Joint count |
   20   * | --- | --- | --- |
   21   * | K1 | JointIndexK1 | kJointCntK1 (22) |
   22   * | T1 | JointIndex | kJointCnt (23) |
   23   * | T2 | JointIndexWith7DofArm | kJointCnt7DofArm (29) |
   24   */
   25  
   26  /** @brief Low-level joint-command topic. @note Supported model: K1 | T1 | T2 */
   27  static const std::string kTopicJointCtrl = "rt/joint_ctrl";
   28  
   29  /** @brief Low-level motor and sensor state topic. @note Supported model: K1 | T1 | T2 */
   30  static const std::string kTopicLowState = "rt/low_state";
   31  
   32  /** @brief Fall and recovery-state topic. @note Supported model: K1 | T1 | T2 */
   33  static const std::string kTopicFallDown = "rt/fall_down";
   34  
   35  /** @brief Planar odometry topic used by MoveController. @note Supported model: K1 | T1 | T2 */
   36  static const std::string kTopicOdometerState = "rt/odometer_state";
   37  
   38  /**
   39   * @brief Installed hand actuator-data topic.
   40   * @note Supported model: K1 | T1 | T2
   41   * @note Requires a compatible hand.
   42   */
   43  static const std::string kTopicBoosterHandData = "rt/booster_hand_data";
   44  
   45  /**
   46   * @brief Touch-sensor data topic for compatible hands.
   47   * @note Availability depends on installed hand hardware, not the robot model.
   48   */
   49  static const std::string kTopicHandTouchData = "rt/booster_hand_touch_data";
   50  
   51  /** @brief Robot transform-tree topic. @note Supported model: K1 | T1 | T2 */
   52  static const std::string kTopicTF = "rt/tf";
   53  
   54  /** @brief Current mode, body-control, and action-state topic. @note Supported model: K1 | T1 | T2 */
   55  static const std::string kTopicRobotStates = "rt/robot_states";
   56  
   57  /**
   58   * @brief Prone-body and visual-kick status topic.
   59   * @note Supported model: K1 | T1 | T2
   60   * @note Current non-inactive prone-body states are produced by T1-specific body
   61   * controllers.
   62   */
   63  static const std::string kTopicProneBodyControlStatus = "rt/prone_body_control_status";
   64  
   65  /**
   66   * @brief Identifier of the recorded upper-body trajectory being replayed.
   67   * @note Supported model: K1 | T1 | T2
   68   * @note Trajectory recording and replay supported model: K1 | T1
   69   */
   70  static const std::string kTopicRobotReplayTrajID = "rt/robot_replay_traj_id";
   71  
   72  /**
   73   * @brief Built-in or custom trained-trajectory execution status topic.
   74   * @note Supported model: K1 | T1 | T2
   75   * @note Trained-trajectory execution supported model: K1 | T2
   76   * @note T1 normally reports an idle state.
   77   */
   78  static const std::string kTopicTrainedTrajStatus = "rt/trained_traj_status";
   79  
   80  /**
   81   * @brief Soccer behavior-state topic.
   82   * @note Supported model: K1 | T1
   83   * @note Soccer mode is disabled on T2.
   84   */
   85  static const std::string kTopicRobocupBehaviorStatus = "rt/robocup_behavior_status";
   86  
   87  /**
   88   * @brief Visual/soccer kick reference-command topic.
   89   * @note Supported model: K1 | T1
   90   * @note T2 has no visual-kick controller.
   91   */
   92  static const std::string kTopicKickReference = "rt/kick_ball";
   93  
   94  /**
   95   * @brief ROS-compatible odometry topic.
   96   * @note Supported model: K1 | T1 | T2
   97   * @note Requires the ROS bridge to be enabled.
   98   */
   99  static const std::string kTopicRosOdometer = "rt/odom";
  100  
  101  /**
  102   * @brief ROS-compatible IMU topic.
  103   * @note Supported model: K1 | T1 | T2
  104   * @note Requires the ROS bridge to be enabled.
  105   */
  106  static const std::string kTopicRosImu = "rt/imu/data";
  107  
  108  /**
  109   * @brief ROS-compatible joint-state topic.
  110   * @note Supported model: K1 | T1 | T2
  111   * @note Requires the ROS bridge to be enabled.
  112   */
  113  static const std::string kTopicRosJointStates = "rt/joint_states";
  114  
  115  /**
  116   * @brief Joint indices for the 23-joint T1 layout.
  117   * @note Supported model: T1
  118   * @note Use JointIndexK1 for K1 and JointIndexWith7DofArm for T2.
  119   */
  120  enum class JointIndex {
  121      kHeadYaw = 0,            ///< Head yaw joint.
  122      kHeadPitch = 1,          ///< Head pitch joint.
  123      kLeftShoulderPitch = 2,  ///< Left shoulder pitch joint.
  124      kLeftShoulderRoll = 3,   ///< Left shoulder roll joint.
  125      kLeftElbowPitch = 4,     ///< Left elbow pitch joint.
  126      kLeftElbowYaw = 5,       ///< Left elbow yaw joint.
  127      kRightShoulderPitch = 6, ///< Right shoulder pitch joint.
  128      kRightShoulderRoll = 7,  ///< Right shoulder roll joint.
  129      kRightElbowPitch = 8,    ///< Right elbow pitch joint.
  130      kRightElbowYaw = 9,      ///< Right elbow yaw joint.
  131      kWaist = 10,             ///< Waist yaw joint.
  132      kLeftHipPitch = 11,      ///< Left hip pitch joint.
  133      kLeftHipRoll = 12,       ///< Left hip roll joint.
  134      kLeftHipYaw = 13,        ///< Left hip yaw joint.
  135      kLeftKneePitch = 14,     ///< Left knee pitch joint.
  136      kCrankUpLeft = 15,       ///< Left upper crank joint.
  137      kCrankDownLeft = 16,     ///< Left lower crank joint.
  138      kRightHipPitch = 17,     ///< Right hip pitch joint.
  139      kRightHipRoll = 18,      ///< Right hip roll joint.
  140      kRightHipYaw = 19,       ///< Right hip yaw joint.
  141      kRightKneePitch = 20,    ///< Right knee pitch joint.
  142      kCrankUpRight = 21,      ///< Right upper crank joint.
  143      kCrankDownRight = 22,    ///< Right lower crank joint.
  144  };
  145  
  146  /**
  147   * @brief Joint indices for the 22-joint K1 layout.
  148   * @note Supported model: K1
  149   * @note K1 has no waist joint in this layout.
  150   */
  151  enum class JointIndexK1 {
  152      kHeadYaw = 0,            ///< Head yaw joint.
  153      kHeadPitch = 1,          ///< Head pitch joint.
  154      kLeftShoulderPitch = 2,  ///< Left shoulder pitch joint.
  155      kLeftShoulderRoll = 3,   ///< Left shoulder roll joint.
  156      kLeftElbowPitch = 4,     ///< Left elbow pitch joint.
  157      kLeftElbowYaw = 5,       ///< Left elbow yaw joint.
  158      kRightShoulderPitch = 6, ///< Right shoulder pitch joint.
  159      kRightShoulderRoll = 7,  ///< Right shoulder roll joint.
  160      kRightElbowPitch = 8,    ///< Right elbow pitch joint.
  161      kRightElbowYaw = 9,      ///< Right elbow yaw joint.
  162      kLeftHipPitch = 10,      ///< Left hip pitch joint.
  163      kLeftHipRoll = 11,       ///< Left hip roll joint.
  164      kLeftHipYaw = 12,        ///< Left hip yaw joint.
  165      kLeftKneePitch = 13,     ///< Left knee pitch joint.
  166      kCrankUpLeft = 14,       ///< Left upper crank joint.
  167      kCrankDownLeft = 15,     ///< Left lower crank joint.
  168      kRightHipPitch = 16,     ///< Right hip pitch joint.
  169      kRightHipRoll = 17,      ///< Right hip roll joint.
  170      kRightHipYaw = 18,       ///< Right hip yaw joint.
  171      kRightKneePitch = 19,    ///< Right knee pitch joint.
  172      kCrankUpRight = 20,      ///< Right upper crank joint.
  173      kCrankDownRight = 21,    ///< Right lower crank joint.
  174  };
  175  
  176  /**
  177   * @brief Joint indices for the 29-joint T2 layout with two 7-DOF arms.
  178   * @note Supported model: T2
  179   */
  180  enum class JointIndexWith7DofArm {
  181      kHeadYaw = 0,            ///< Head yaw joint.
  182      kHeadPitch = 1,          ///< Head pitch joint.
  183      kLeftShoulderPitch = 2,  ///< Left shoulder pitch joint.
  184      kLeftShoulderRoll = 3,   ///< Left shoulder roll joint.
  185      kLeftElbowPitch = 4,     ///< Left elbow pitch joint.
  186      kLeftElbowYaw = 5,       ///< Left elbow yaw joint.
  187      kLeftWristPitch = 6,     ///< Left wrist pitch joint.
  188      kLeftWristYaw = 7,       ///< Left wrist yaw joint.
  189      kLeftHandRoll = 8,       ///< Left hand roll joint.
  190      kRightShoulderPitch = 9, ///< Right shoulder pitch joint.
  191      kRightShoulderRoll = 10, ///< Right shoulder roll joint.
  192      kRightElbowPitch = 11,   ///< Right elbow pitch joint.
  193      kRightElbowYaw = 12,     ///< Right elbow yaw joint.
  194      kRightWristPitch = 13,   ///< Right wrist pitch joint.
  195      kRightWristYaw = 14,     ///< Right wrist yaw joint.
  196      kRightHandRoll = 15,     ///< Right hand roll joint.
  197      kWaist = 16,             ///< Waist yaw joint.
  198      kLeftHipPitch = 17,      ///< Left hip pitch joint.
  199      kLeftHipRoll = 18,       ///< Left hip roll joint.
  200      kLeftHipYaw = 19,        ///< Left hip yaw joint.
  201      kLeftKneePitch = 20,     ///< Left knee pitch joint.
  202      kCrankUpLeft = 21,       ///< Left upper crank joint.
  203      kCrankDownLeft = 22,     ///< Left lower crank joint.
  204      kRightHipPitch = 23,     ///< Right hip pitch joint.
  205      kRightHipRoll = 24,      ///< Right hip roll joint.
  206      kRightHipYaw = 25,       ///< Right hip yaw joint.
  207      kRightKneePitch = 26,    ///< Right knee pitch joint.
  208      kCrankUpRight = 27,      ///< Right upper crank joint.
  209      kCrankDownRight = 28     ///< Right lower crank joint.
  210  };
  211  
  212  static const size_t kJointCnt = 23;        ///< Number of joints in the T1 layout.
  213  static const size_t kJointCnt7DofArm = 29; ///< Number of joints in the T2 layout.
  214  static const size_t kJointCntK1 = 22;      ///< Number of joints in the K1 layout.
  215  
  216  /** @brief Selects the left or right hand. @note Supported model: K1 | T1 | T2 */
  217  enum HandIndex {
  218      kLeftHand = 0,  ///< Left hand or gripper.
  219      kRightHand = 1, ///< Right hand or gripper.
  220  };
  221  
  222  /**
  223   * @brief Hand hardware identifiers used by dexterous-hand commands.
  224   * @note Support depends on the hand hardware returned by
  225   * B1LocoClient::GetHands(), not solely on the robot model.
  226   */
  227  enum class BoosterHandType {
  228      kInspireHand = 0,      ///< Inspire dexterous hand without touch reporting.
  229      kInspireTouchHand = 2, ///< Inspire dexterous hand with touch sensing.
  230      kRevoHand = 3,         ///< Revo dexterous hand.
  231      kUnknown = -1,         ///< Unknown or unavailable hand type.
  232  };
  233  
  234  /**
  235   * @brief Start/stop command convention used by hand actions.
  236   *
  237   * For high-level gestures, kHandOpen conventionally starts the action and
  238   * kHandClose stops it. Individual APIs may impose additional restrictions;
  239   * for example, T2 hand waving does not support manual stop.
  240   */
  241  enum HandAction {
  242      kHandOpen = 0,  ///< Open the hand or start the selected hand action.
  243      kHandClose = 1, ///< Close the hand or stop the selected hand action.
  244  };
  245  
  246  /** @brief Linux input event types emitted by a remote controller device. */
  247  enum RemoteControllerEvent {
  248      NONE = 0,            ///< No event.
  249      AXIS = 0x600,        ///< Analog-axis motion.
  250      HAT = 0x602,         ///< Directional-hat position change.
  251      BUTTON_DOWN = 0x603, ///< Button pressed.
  252      BUTTON_UP = 0x604,   ///< Button released.
  253      REMOVE = 0x606       ///< Controller device removed.
  254  };
  255  
  256  }
  257  }
  258  } // namespace booster::robot::b1
  259  
  260  #endif // BOOSTER_ROBOTICS_SDK_B1_API_CONST_HPP
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #ifndef BOOSTER_ROBOTICS_SDK_B1_API_CONST_HPP | Preprocessor directive | Applies #ifndef BOOSTER_ROBOTICS_SDK_B1_API_CONST_HPP before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #define BOOSTER_ROBOTICS_SDK_B1_API_CONST_HPP | Preprocessor directive | Applies #define BOOSTER_ROBOTICS_SDK_B1_API_CONST_HPP before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | namespace b1 { | Statement / continuation | Contributes namespace b1 { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | * @file b1_api_const.hpp | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | * @brief Topic names, joint layouts, and small command enums for B1 robots. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | * The low-level joint arrays are model-specific and must be paired with the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | * matching joint-count constant. Sending a command with the wrong layout can | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | * address the wrong actuator or cause the robot to reject the message. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | * @par Joint layouts | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 19 | * \| Robot model \| Joint enum \| Joint count \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | * \| --- \| --- \| --- \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | * \| K1 \| JointIndexK1 \| kJointCntK1 (22) \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | * \| T1 \| JointIndex \| kJointCnt (23) \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | * \| T2 \| JointIndexWith7DofArm \| kJointCnt7DofArm (29) \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | /** @brief Low-level joint-command topic. @note Supported model: K1 \| T1 \| T2 */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | static const std::string kTopicJointCtrl = "rt/joint_ctrl"; | Statement / continuation | Contributes static const std::string kTopicJointCtrl = "rt/joint_ctrl"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | /** @brief Low-level motor and sensor state topic. @note Supported model: K1 \| T1 \| T2 */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | static const std::string kTopicLowState = "rt/low_state"; | Statement / continuation | Contributes static const std::string kTopicLowState = "rt/low_state"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | /** @brief Fall and recovery-state topic. @note Supported model: K1 \| T1 \| T2 */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | static const std::string kTopicFallDown = "rt/fall_down"; | Statement / continuation | Contributes static const std::string kTopicFallDown = "rt/fall_down"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | /** @brief Planar odometry topic used by MoveController. @note Supported model: K1 \| T1 \| T2 */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | static const std::string kTopicOdometerState = "rt/odometer_state"; | Statement / continuation | Contributes static const std::string kTopicOdometerState = "rt/odometer_state"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | * @brief Installed hand actuator-data topic. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | * @note Requires a compatible hand. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | static const std::string kTopicBoosterHandData = "rt/booster_hand_data"; | Statement / continuation | Contributes static const std::string kTopicBoosterHandData = "rt/booster_hand_data"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | * @brief Touch-sensor data topic for compatible hands. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | * @note Availability depends on installed hand hardware, not the robot model. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | static const std::string kTopicHandTouchData = "rt/booster_hand_touch_data"; | Statement / continuation | Contributes static const std::string kTopicHandTouchData = "rt/booster_hand_touch_data"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | /** @brief Robot transform-tree topic. @note Supported model: K1 \| T1 \| T2 */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | static const std::string kTopicTF = "rt/tf"; | Statement / continuation | Contributes static const std::string kTopicTF = "rt/tf"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | /** @brief Current mode, body-control, and action-state topic. @note Supported model: K1 \| T1 \| T2 */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 55 | static const std::string kTopicRobotStates = "rt/robot_states"; | Statement / continuation | Contributes static const std::string kTopicRobotStates = "rt/robot_states"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | * @brief Prone-body and visual-kick status topic. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | * @note Current non-inactive prone-body states are produced by T1-specific body | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | * controllers. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 62 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | static const std::string kTopicProneBodyControlStatus = "rt/prone_body_control_status"; | Statement / continuation | Contributes static const std::string kTopicProneBodyControlStatus = "rt/prone_body_control_status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | * @brief Identifier of the recorded upper-body trajectory being replayed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | * @note Trajectory recording and replay supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 70 | static const std::string kTopicRobotReplayTrajID = "rt/robot_replay_traj_id"; | Statement / continuation | Contributes static const std::string kTopicRobotReplayTrajID = "rt/robot_replay_traj_id"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | * @brief Built-in or custom trained-trajectory execution status topic. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | * @note Trained-trajectory execution supported model: K1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | * @note T1 normally reports an idle state. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | static const std::string kTopicTrainedTrajStatus = "rt/trained_traj_status"; | Statement / continuation | Contributes static const std::string kTopicTrainedTrajStatus = "rt/trained_traj_status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | * @brief Soccer behavior-state topic. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 | * @note Soccer mode is disabled on T2. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 84 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | static const std::string kTopicRobocupBehaviorStatus = "rt/robocup_behavior_status"; | Statement / continuation | Contributes static const std::string kTopicRobocupBehaviorStatus = "rt/robocup_behavior_status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 88 | * @brief Visual/soccer kick reference-command topic. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 90 | * @note T2 has no visual-kick controller. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 91 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 92 | static const std::string kTopicKickReference = "rt/kick_ball"; | Statement / continuation | Contributes static const std::string kTopicKickReference = "rt/kick_ball"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 95 | * @brief ROS-compatible odometry topic. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 96 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 97 | * @note Requires the ROS bridge to be enabled. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 98 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 | static const std::string kTopicRosOdometer = "rt/odom"; | Statement / continuation | Contributes static const std::string kTopicRosOdometer = "rt/odom"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 | * @brief ROS-compatible IMU topic. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 103 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 104 | * @note Requires the ROS bridge to be enabled. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 106 | static const std::string kTopicRosImu = "rt/imu/data"; | Statement / continuation | Contributes static const std::string kTopicRosImu = "rt/imu/data"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 109 | * @brief ROS-compatible joint-state topic. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 110 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 111 | * @note Requires the ROS bridge to be enabled. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 112 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 113 | static const std::string kTopicRosJointStates = "rt/joint_states"; | Statement / continuation | Contributes static const std::string kTopicRosJointStates = "rt/joint_states"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 116 | * @brief Joint indices for the 23-joint T1 layout. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 117 | * @note Supported model: T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | * @note Use JointIndexK1 for K1 and JointIndexWith7DofArm for T2. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 119 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 120 | enum class JointIndex { | Statement / continuation | Contributes enum class JointIndex { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | kHeadYaw = 0,            ///&lt; Head yaw joint. | Configuration field | Sets kHeadYaw to 0, ///&lt; Head yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | kHeadPitch = 1,          ///&lt; Head pitch joint. | Configuration field | Sets kHeadPitch to 1, ///&lt; Head pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | kLeftShoulderPitch = 2,  ///&lt; Left shoulder pitch joint. | Configuration field | Sets kLeftShoulderPitch to 2, ///&lt; Left shoulder pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | kLeftShoulderRoll = 3,   ///&lt; Left shoulder roll joint. | Configuration field | Sets kLeftShoulderRoll to 3, ///&lt; Left shoulder roll joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | kLeftElbowPitch = 4,     ///&lt; Left elbow pitch joint. | Configuration field | Sets kLeftElbowPitch to 4, ///&lt; Left elbow pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | kLeftElbowYaw = 5,       ///&lt; Left elbow yaw joint. | Configuration field | Sets kLeftElbowYaw to 5, ///&lt; Left elbow yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | kRightShoulderPitch = 6, ///&lt; Right shoulder pitch joint. | Configuration field | Sets kRightShoulderPitch to 6, ///&lt; Right shoulder pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | kRightShoulderRoll = 7,  ///&lt; Right shoulder roll joint. | Configuration field | Sets kRightShoulderRoll to 7, ///&lt; Right shoulder roll joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | kRightElbowPitch = 8,    ///&lt; Right elbow pitch joint. | Configuration field | Sets kRightElbowPitch to 8, ///&lt; Right elbow pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | kRightElbowYaw = 9,      ///&lt; Right elbow yaw joint. | Configuration field | Sets kRightElbowYaw to 9, ///&lt; Right elbow yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | kWaist = 10,             ///&lt; Waist yaw joint. | Configuration field | Sets kWaist to 10, ///&lt; Waist yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | kLeftHipPitch = 11,      ///&lt; Left hip pitch joint. | Configuration field | Sets kLeftHipPitch to 11, ///&lt; Left hip pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | kLeftHipRoll = 12,       ///&lt; Left hip roll joint. | Configuration field | Sets kLeftHipRoll to 12, ///&lt; Left hip roll joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | kLeftHipYaw = 13,        ///&lt; Left hip yaw joint. | Configuration field | Sets kLeftHipYaw to 13, ///&lt; Left hip yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | kLeftKneePitch = 14,     ///&lt; Left knee pitch joint. | Configuration field | Sets kLeftKneePitch to 14, ///&lt; Left knee pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | kCrankUpLeft = 15,       ///&lt; Left upper crank joint. | Configuration field | Sets kCrankUpLeft to 15, ///&lt; Left upper crank joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | kCrankDownLeft = 16,     ///&lt; Left lower crank joint. | Configuration field | Sets kCrankDownLeft to 16, ///&lt; Left lower crank joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | kRightHipPitch = 17,     ///&lt; Right hip pitch joint. | Configuration field | Sets kRightHipPitch to 17, ///&lt; Right hip pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | kRightHipRoll = 18,      ///&lt; Right hip roll joint. | Configuration field | Sets kRightHipRoll to 18, ///&lt; Right hip roll joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | kRightHipYaw = 19,       ///&lt; Right hip yaw joint. | Configuration field | Sets kRightHipYaw to 19, ///&lt; Right hip yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | kRightKneePitch = 20,    ///&lt; Right knee pitch joint. | Configuration field | Sets kRightKneePitch to 20, ///&lt; Right knee pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | kCrankUpRight = 21,      ///&lt; Right upper crank joint. | Configuration field | Sets kCrankUpRight to 21, ///&lt; Right upper crank joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | kCrankDownRight = 22,    ///&lt; Right lower crank joint. | Configuration field | Sets kCrankDownRight to 22, ///&lt; Right lower crank joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 147 | * @brief Joint indices for the 22-joint K1 layout. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 148 | * @note Supported model: K1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 149 | * @note K1 has no waist joint in this layout. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 150 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 151 | enum class JointIndexK1 { | Statement / continuation | Contributes enum class JointIndexK1 { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | kHeadYaw = 0,            ///&lt; Head yaw joint. | Configuration field | Sets kHeadYaw to 0, ///&lt; Head yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | kHeadPitch = 1,          ///&lt; Head pitch joint. | Configuration field | Sets kHeadPitch to 1, ///&lt; Head pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | kLeftShoulderPitch = 2,  ///&lt; Left shoulder pitch joint. | Configuration field | Sets kLeftShoulderPitch to 2, ///&lt; Left shoulder pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | kLeftShoulderRoll = 3,   ///&lt; Left shoulder roll joint. | Configuration field | Sets kLeftShoulderRoll to 3, ///&lt; Left shoulder roll joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | kLeftElbowPitch = 4,     ///&lt; Left elbow pitch joint. | Configuration field | Sets kLeftElbowPitch to 4, ///&lt; Left elbow pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | kLeftElbowYaw = 5,       ///&lt; Left elbow yaw joint. | Configuration field | Sets kLeftElbowYaw to 5, ///&lt; Left elbow yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | kRightShoulderPitch = 6, ///&lt; Right shoulder pitch joint. | Configuration field | Sets kRightShoulderPitch to 6, ///&lt; Right shoulder pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | kRightShoulderRoll = 7,  ///&lt; Right shoulder roll joint. | Configuration field | Sets kRightShoulderRoll to 7, ///&lt; Right shoulder roll joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | kRightElbowPitch = 8,    ///&lt; Right elbow pitch joint. | Configuration field | Sets kRightElbowPitch to 8, ///&lt; Right elbow pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | kRightElbowYaw = 9,      ///&lt; Right elbow yaw joint. | Configuration field | Sets kRightElbowYaw to 9, ///&lt; Right elbow yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | kLeftHipPitch = 10,      ///&lt; Left hip pitch joint. | Configuration field | Sets kLeftHipPitch to 10, ///&lt; Left hip pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | kLeftHipRoll = 11,       ///&lt; Left hip roll joint. | Configuration field | Sets kLeftHipRoll to 11, ///&lt; Left hip roll joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | kLeftHipYaw = 12,        ///&lt; Left hip yaw joint. | Configuration field | Sets kLeftHipYaw to 12, ///&lt; Left hip yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | kLeftKneePitch = 13,     ///&lt; Left knee pitch joint. | Configuration field | Sets kLeftKneePitch to 13, ///&lt; Left knee pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | kCrankUpLeft = 14,       ///&lt; Left upper crank joint. | Configuration field | Sets kCrankUpLeft to 14, ///&lt; Left upper crank joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | kCrankDownLeft = 15,     ///&lt; Left lower crank joint. | Configuration field | Sets kCrankDownLeft to 15, ///&lt; Left lower crank joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | kRightHipPitch = 16,     ///&lt; Right hip pitch joint. | Configuration field | Sets kRightHipPitch to 16, ///&lt; Right hip pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | kRightHipRoll = 17,      ///&lt; Right hip roll joint. | Configuration field | Sets kRightHipRoll to 17, ///&lt; Right hip roll joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | kRightHipYaw = 18,       ///&lt; Right hip yaw joint. | Configuration field | Sets kRightHipYaw to 18, ///&lt; Right hip yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | kRightKneePitch = 19,    ///&lt; Right knee pitch joint. | Configuration field | Sets kRightKneePitch to 19, ///&lt; Right knee pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | kCrankUpRight = 20,      ///&lt; Right upper crank joint. | Configuration field | Sets kCrankUpRight to 20, ///&lt; Right upper crank joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | kCrankDownRight = 21,    ///&lt; Right lower crank joint. | Configuration field | Sets kCrankDownRight to 21, ///&lt; Right lower crank joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 177 | * @brief Joint indices for the 29-joint T2 layout with two 7-DOF arms. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 178 | * @note Supported model: T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 179 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 180 | enum class JointIndexWith7DofArm { | Statement / continuation | Contributes enum class JointIndexWith7DofArm { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | kHeadYaw = 0,            ///&lt; Head yaw joint. | Configuration field | Sets kHeadYaw to 0, ///&lt; Head yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | kHeadPitch = 1,          ///&lt; Head pitch joint. | Configuration field | Sets kHeadPitch to 1, ///&lt; Head pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | kLeftShoulderPitch = 2,  ///&lt; Left shoulder pitch joint. | Configuration field | Sets kLeftShoulderPitch to 2, ///&lt; Left shoulder pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | kLeftShoulderRoll = 3,   ///&lt; Left shoulder roll joint. | Configuration field | Sets kLeftShoulderRoll to 3, ///&lt; Left shoulder roll joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | kLeftElbowPitch = 4,     ///&lt; Left elbow pitch joint. | Configuration field | Sets kLeftElbowPitch to 4, ///&lt; Left elbow pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | kLeftElbowYaw = 5,       ///&lt; Left elbow yaw joint. | Configuration field | Sets kLeftElbowYaw to 5, ///&lt; Left elbow yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | kLeftWristPitch = 6,     ///&lt; Left wrist pitch joint. | Configuration field | Sets kLeftWristPitch to 6, ///&lt; Left wrist pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | kLeftWristYaw = 7,       ///&lt; Left wrist yaw joint. | Configuration field | Sets kLeftWristYaw to 7, ///&lt; Left wrist yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | kLeftHandRoll = 8,       ///&lt; Left hand roll joint. | Configuration field | Sets kLeftHandRoll to 8, ///&lt; Left hand roll joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | kRightShoulderPitch = 9, ///&lt; Right shoulder pitch joint. | Configuration field | Sets kRightShoulderPitch to 9, ///&lt; Right shoulder pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | kRightShoulderRoll = 10, ///&lt; Right shoulder roll joint. | Configuration field | Sets kRightShoulderRoll to 10, ///&lt; Right shoulder roll joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | kRightElbowPitch = 11,   ///&lt; Right elbow pitch joint. | Configuration field | Sets kRightElbowPitch to 11, ///&lt; Right elbow pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | kRightElbowYaw = 12,     ///&lt; Right elbow yaw joint. | Configuration field | Sets kRightElbowYaw to 12, ///&lt; Right elbow yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | kRightWristPitch = 13,   ///&lt; Right wrist pitch joint. | Configuration field | Sets kRightWristPitch to 13, ///&lt; Right wrist pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | kRightWristYaw = 14,     ///&lt; Right wrist yaw joint. | Configuration field | Sets kRightWristYaw to 14, ///&lt; Right wrist yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | kRightHandRoll = 15,     ///&lt; Right hand roll joint. | Configuration field | Sets kRightHandRoll to 15, ///&lt; Right hand roll joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | kWaist = 16,             ///&lt; Waist yaw joint. | Configuration field | Sets kWaist to 16, ///&lt; Waist yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | kLeftHipPitch = 17,      ///&lt; Left hip pitch joint. | Configuration field | Sets kLeftHipPitch to 17, ///&lt; Left hip pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | kLeftHipRoll = 18,       ///&lt; Left hip roll joint. | Configuration field | Sets kLeftHipRoll to 18, ///&lt; Left hip roll joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | kLeftHipYaw = 19,        ///&lt; Left hip yaw joint. | Configuration field | Sets kLeftHipYaw to 19, ///&lt; Left hip yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | kLeftKneePitch = 20,     ///&lt; Left knee pitch joint. | Configuration field | Sets kLeftKneePitch to 20, ///&lt; Left knee pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | kCrankUpLeft = 21,       ///&lt; Left upper crank joint. | Configuration field | Sets kCrankUpLeft to 21, ///&lt; Left upper crank joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | kCrankDownLeft = 22,     ///&lt; Left lower crank joint. | Configuration field | Sets kCrankDownLeft to 22, ///&lt; Left lower crank joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | kRightHipPitch = 23,     ///&lt; Right hip pitch joint. | Configuration field | Sets kRightHipPitch to 23, ///&lt; Right hip pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | kRightHipRoll = 24,      ///&lt; Right hip roll joint. | Configuration field | Sets kRightHipRoll to 24, ///&lt; Right hip roll joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | kRightHipYaw = 25,       ///&lt; Right hip yaw joint. | Configuration field | Sets kRightHipYaw to 25, ///&lt; Right hip yaw joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | kRightKneePitch = 26,    ///&lt; Right knee pitch joint. | Configuration field | Sets kRightKneePitch to 26, ///&lt; Right knee pitch joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | kCrankUpRight = 27,      ///&lt; Right upper crank joint. | Configuration field | Sets kCrankUpRight to 27, ///&lt; Right upper crank joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | kCrankDownRight = 28     ///&lt; Right lower crank joint. | Configuration field | Sets kCrankDownRight to 28 ///&lt; Right lower crank joint.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | static const size_t kJointCnt = 23;        ///&lt; Number of joints in the T1 layout. | Statement / continuation | Contributes static const size_t kJointCnt = 23; ///&lt; Number of joints in the T1 layout. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | static const size_t kJointCnt7DofArm = 29; ///&lt; Number of joints in the T2 layout. | Statement / continuation | Contributes static const size_t kJointCnt7DofArm = 29; ///&lt; Number of joints in the T2 layout. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | static const size_t kJointCntK1 = 22;      ///&lt; Number of joints in the K1 layout. | Statement / continuation | Contributes static const size_t kJointCntK1 = 22; ///&lt; Number of joints in the K1 layout. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | /** @brief Selects the left or right hand. @note Supported model: K1 \| T1 \| T2 */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 217 | enum HandIndex { | Statement / continuation | Contributes enum HandIndex { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | kLeftHand = 0,  ///&lt; Left hand or gripper. | Configuration field | Sets kLeftHand to 0, ///&lt; Left hand or gripper.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | kRightHand = 1, ///&lt; Right hand or gripper. | Configuration field | Sets kRightHand to 1, ///&lt; Right hand or gripper.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 223 | * @brief Hand hardware identifiers used by dexterous-hand commands. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 224 | * @note Support depends on the hand hardware returned by | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 225 | * B1LocoClient::GetHands(), not solely on the robot model. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 226 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 227 | enum class BoosterHandType { | Statement / continuation | Contributes enum class BoosterHandType { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | kInspireHand = 0,      ///&lt; Inspire dexterous hand without touch reporting. | Configuration field | Sets kInspireHand to 0, ///&lt; Inspire dexterous hand without touch reporting.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | kInspireTouchHand = 2, ///&lt; Inspire dexterous hand with touch sensing. | Configuration field | Sets kInspireTouchHand to 2, ///&lt; Inspire dexterous hand with touch sensing.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | kRevoHand = 3,         ///&lt; Revo dexterous hand. | Configuration field | Sets kRevoHand to 3, ///&lt; Revo dexterous hand.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | kUnknown = -1,         ///&lt; Unknown or unavailable hand type. | Configuration field | Sets kUnknown to -1, ///&lt; Unknown or unavailable hand type.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 235 | * @brief Start/stop command convention used by hand actions. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 236 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | * For high-level gestures, kHandOpen conventionally starts the action and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 238 | * kHandClose stops it. Individual APIs may impose additional restrictions; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 239 | * for example, T2 hand waving does not support manual stop. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 240 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 241 | enum HandAction { | Statement / continuation | Contributes enum HandAction { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | kHandOpen = 0,  ///&lt; Open the hand or start the selected hand action. | Configuration field | Sets kHandOpen to 0, ///&lt; Open the hand or start the selected hand action.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | kHandClose = 1, ///&lt; Close the hand or stop the selected hand action. | Configuration field | Sets kHandClose to 1, ///&lt; Close the hand or stop the selected hand action.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | /** @brief Linux input event types emitted by a remote controller device. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 247 | enum RemoteControllerEvent { | Statement / continuation | Contributes enum RemoteControllerEvent { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | NONE = 0,            ///&lt; No event. | Configuration field | Sets NONE to 0, ///&lt; No event.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | AXIS = 0x600,        ///&lt; Analog-axis motion. | Configuration field | Sets AXIS to 0x600, ///&lt; Analog-axis motion.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | HAT = 0x602,         ///&lt; Directional-hat position change. | Configuration field | Sets HAT to 0x602, ///&lt; Directional-hat position change.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 251 | BUTTON_DOWN = 0x603, ///&lt; Button pressed. | Configuration field | Sets BUTTON_DOWN to 0x603, ///&lt; Button pressed.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | BUTTON_UP = 0x604,   ///&lt; Button released. | Configuration field | Sets BUTTON_UP to 0x604, ///&lt; Button released.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | REMOVE = 0x606       ///&lt; Controller device removed. | Configuration field | Sets REMOVE to 0x606 ///&lt; Controller device removed.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 257 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 258 | } // namespace booster::robot::b1 | Statement / continuation | Contributes } // namespace booster::robot::b1 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | #endif // BOOSTER_ROBOTICS_SDK_B1_API_CONST_HPP | Preprocessor directive | Applies #endif // BOOSTER_ROBOTICS_SDK_B1_API_CONST_HPP before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |

<a id="f-4dbd992e88e741"></a>

#### 10.749 Booster_T2/docs/section05/b1_arm_sdk_example.txt

- Package and format — · text · hardware-facing or SDK; inspect gates. 139 lines.
- Role b1 arm sdk example — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  #include <array>
    2  #include <chrono>
    3  #include <iostream>
    4  #include <thread>
    5  
    6  
    7  #include <booster/idl/b1/LowCmd.h>
    8  #include <booster/idl/b1/MotorCmd.h>
    9  #include <booster/robot/channel/channel_publisher.hpp>
   10  #include <booster/robot/b1/b1_api_const.hpp>
   11  
   12  static const std::string kTopicArmSDK = "rt/joint_ctrl";
   13  
   14  int main(int argc, char const *argv[]) {
   15    if (argc < 2) {
   16      std::cout << "Usage: " << argv[0] << " networkInterface" << std::endl;
   17      exit(-1);
   18    }
   19  
   20    booster::robot::ChannelFactory::Instance()->Init(0, argv[1]);
   21  
   22    booster::robot::ChannelPublisherPtr< booster_interface::msg::LowCmd>
   23        arm_sdk_publisher;
   24    booster_interface::msg::LowCmd msg;
   25  
   26    arm_sdk_publisher.reset(
   27        new booster::robot::ChannelPublisher<booster_interface::msg::LowCmd>(
   28            kTopicArmSDK));
   29    arm_sdk_publisher->InitChannel();
   30  
   31    std::array<booster::robot::b1::JointIndex, 8> arm_joints = {
   32        booster::robot::b1::JointIndex::kLeftShoulderPitch,  booster::robot::b1::JointIndex::kLeftShoulderRoll,
   33        booster::robot::b1::JointIndex::kLeftElbowPitch,    booster::robot::b1::JointIndex::kLeftElbowYaw,
   34        booster::robot::b1::JointIndex::kRightShoulderPitch, booster::robot::b1::JointIndex::kRightShoulderRoll,
   35        booster::robot::b1::JointIndex::kRightElbowPitch,   booster::robot::b1::JointIndex::kRightElbowYaw};
   36  
   37    // init control params
   38    float weight = 0.f;
   39    float weight_rate = 0.2f;
   40  
   41    float kp = 60.f;
   42    float kd = 1.5f;
   43    float dq = 0.f;
   44    float tau_ff = 0.f;
   45  
   46    float control_dt = 0.02f;
   47    float max_joint_velocity = 0.5f;
   48  
   49    float weight_margin = weight_rate * control_dt;
   50    float max_joint_delta = max_joint_velocity * control_dt;
   51    auto sleep_time =
   52        std::chrono::milliseconds(static_cast<int>(control_dt / 0.001f));
   53  
   54    // init pos
   55    std::array<float, 8> init_pos{};
   56  
   57    // target pos
   58    std::array<float, 8> target_pos = {0.1f, -1.5,  0.0, -0.2,
   59                                       0.1f, 1.5, 0.f, 0.2};
   60  
   61    // wait for init
   62    std::cout << "Press ENTER to init arms ...";
   63    std::cin.get();
   64  
   65    // set init pos
   66    std::cout << "Initailizing arms ...";
   67    float init_time = 5.0f;
   68    int init_time_steps = static_cast<int>(init_time / control_dt);
   69  
   70    for (size_t i = 0; i < booster::robot::b1::kJointCnt; i++) {
   71        booster_interface::msg::MotorCmd motor_cmd;
   72        msg.motor_cmd().push_back(motor_cmd);
   73    }
   74  
   75    for (int i = 0; i < init_time_steps; ++i) {
   76      // increase weight
   77      weight += weight_margin;
   78      weight = std::clamp(weight, 0.f, 0.5f);
   79      std::cout << weight << std::endl;
   80  
   81      // set control joints
   82      for (int j = 0; j < init_pos.size(); ++j) {
   83        msg.motor_cmd().at(int(arm_joints.at(j))).q(init_pos.at(j));
   84        msg.motor_cmd().at(int(arm_joints.at(j))).dq(dq);
   85        msg.motor_cmd().at(int(arm_joints.at(j))).kp(kp);
   86        msg.motor_cmd().at(int(arm_joints.at(j))).kd(kd);
   87        msg.motor_cmd().at(int(arm_joints.at(j))).tau(tau_ff);
   88        msg.motor_cmd().at(int(arm_joints.at(j))).weight(weight);
   89      }
   90  
   91      // send dds msg
   92      arm_sdk_publisher->Write(&msg);
   93  
   94      // sleep
   95      std::this_thread::sleep_for(sleep_time);
   96    }
   97  
   98    std::cout << "Done!" << std::endl;
   99  
  100    // wait for control
  101    std::cout << "Press ENTER to start arm ctrl ..." << std::endl;
  102    std::cin.get();
  103  
  104    // start control
  105    std::cout << "Start arm ctrl!" << std::endl;
  106    float period = 5.f;
  107    int num_time_steps = static_cast<int>(period / control_dt);
  108  
  109    std::array<float, 8> current_jpos_des{};
  110  
  111    // lift arms up
  112    for (int i = 0; i < num_time_steps; ++i) {
  113      // update jpos des
  114      for (int j = 0; j < init_pos.size(); ++j) {
  115        current_jpos_des.at(j) +=
  116            std::clamp(target_pos.at(j) - current_jpos_des.at(j),
  117                       -max_joint_delta, max_joint_delta);
  118      }
  119  
  120      // set control joints
  121      for (int j = 0; j < init_pos.size(); ++j) {
  122        msg.motor_cmd().at(int(arm_joints.at(j))).q(current_jpos_des.at(j));
  123        msg.motor_cmd().at(int(arm_joints.at(j))).dq(dq);
  124        msg.motor_cmd().at(int(arm_joints.at(j))).kp(kp);
  125        msg.motor_cmd().at(int(arm_joints.at(j))).kd(kd);
  126        msg.motor_cmd().at(int(arm_joints.at(j))).tau(tau_ff);
  127      }
  128  
  129      // send dds msg
  130      arm_sdk_publisher->Write(&msg);
  131  
  132      // sleep
  133      std::this_thread::sleep_for(sleep_time);
  134    }
  135  
  136    std::cout << "Done!" << std::endl;
  137  
  138    return 0;
  139  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;array&gt; | Preprocessor directive | Applies #include &lt;array&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;chrono&gt; | Preprocessor directive | Applies #include &lt;chrono&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;thread&gt; | Preprocessor directive | Applies #include &lt;thread&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | #include &lt;booster/idl/b1/LowCmd.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/b1/LowCmd.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;booster/idl/b1/MotorCmd.h&gt; | Preprocessor directive | Applies #include &lt;booster/idl/b1/MotorCmd.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include &lt;booster/robot/channel/channel_publisher.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_publisher.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 | #include &lt;booster/robot/b1/b1_api_const.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_api_const.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | static const std::string kTopicArmSDK = "rt/joint_ctrl"; | Statement / continuation | Contributes static const std::string kTopicArmSDK = "rt/joint_ctrl"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | int main(int argc, char const *argv[]) { | Statement / continuation | Contributes int main(int argc, char const *argv[]) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | if (argc &lt; 2) { | Statement / continuation | Contributes if (argc &lt; 2) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | std::cout &lt;&lt; "Usage: " &lt;&lt; argv[0] &lt;&lt; " networkInterface" &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Usage: " &lt;&lt; argv[0] &lt;&lt; " networkInterface" &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | exit(-1); | Statement / continuation | Contributes exit(-1); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | booster::robot::ChannelFactory::Instance()-&gt;Init(0, argv[1]); | Configuration field | Sets booster to :robot::ChannelFactory::Instance()-&gt;Init(0, argv[1]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | booster::robot::ChannelPublisherPtr&lt; booster_interface::msg::LowCmd&gt; | Configuration field | Sets booster to :robot::ChannelPublisherPtr&lt; booster_interface::msg::LowCmd&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | arm_sdk_publisher; | Statement / continuation | Contributes arm_sdk_publisher; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | booster_interface::msg::LowCmd msg; | Configuration field | Sets booster_interface to :msg::LowCmd msg;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | arm_sdk_publisher.reset( | Statement / continuation | Contributes arm_sdk_publisher.reset( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | new booster::robot::ChannelPublisher&lt;booster_interface::msg::LowCmd&gt;( | Statement / continuation | Contributes new booster::robot::ChannelPublisher&lt;booster_interface::msg::LowCmd&gt;( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | kTopicArmSDK)); | Statement / continuation | Contributes kTopicArmSDK)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | arm_sdk_publisher-&gt;InitChannel(); | Statement / continuation | Contributes arm_sdk_publisher-&gt;InitChannel(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | std::array&lt;booster::robot::b1::JointIndex, 8&gt; arm_joints = { | Configuration field | Sets std to :array&lt;booster::robot::b1::JointIndex, 8&gt; arm_joints = {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | booster::robot::b1::JointIndex::kLeftShoulderPitch,  booster::robot::b1::JointIndex::kLeftShoulderRoll, | Configuration field | Sets booster to :robot::b1::JointIndex::kLeftShoulderPitch, booster::robot::b1::JointIndex::kLeftShoulderRoll,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | booster::robot::b1::JointIndex::kLeftElbowPitch,    booster::robot::b1::JointIndex::kLeftElbowYaw, | Configuration field | Sets booster to :robot::b1::JointIndex::kLeftElbowPitch, booster::robot::b1::JointIndex::kLeftElbowYaw,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | booster::robot::b1::JointIndex::kRightShoulderPitch, booster::robot::b1::JointIndex::kRightShoulderRoll, | Configuration field | Sets booster to :robot::b1::JointIndex::kRightShoulderPitch, booster::robot::b1::JointIndex::kRightShoulderRoll,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | booster::robot::b1::JointIndex::kRightElbowPitch,   booster::robot::b1::JointIndex::kRightElbowYaw}; | Configuration field | Sets booster to :robot::b1::JointIndex::kRightElbowPitch, booster::robot::b1::JointIndex::kRightElbowYaw};. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | // init control params | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | float weight = 0.f; | Statement / continuation | Contributes float weight = 0.f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | float weight_rate = 0.2f; | Statement / continuation | Contributes float weight_rate = 0.2f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | float kp = 60.f; | Statement / continuation | Contributes float kp = 60.f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | float kd = 1.5f; | Statement / continuation | Contributes float kd = 1.5f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | float dq = 0.f; | Statement / continuation | Contributes float dq = 0.f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | float tau_ff = 0.f; | Statement / continuation | Contributes float tau_ff = 0.f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | float control_dt = 0.02f; | Statement / continuation | Contributes float control_dt = 0.02f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | float max_joint_velocity = 0.5f; | Statement / continuation | Contributes float max_joint_velocity = 0.5f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | float weight_margin = weight_rate * control_dt; | Statement / continuation | Contributes float weight_margin = weight_rate * control_dt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | float max_joint_delta = max_joint_velocity * control_dt; | Statement / continuation | Contributes float max_joint_delta = max_joint_velocity * control_dt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | auto sleep_time = | Statement / continuation | Contributes auto sleep_time = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | std::chrono::milliseconds(static_cast&lt;int&gt;(control_dt / 0.001f)); | Configuration field | Sets std to :chrono::milliseconds(static_cast&lt;int&gt;(control_dt / 0.001f));. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | // init pos | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 55 | std::array&lt;float, 8&gt; init_pos{}; | Configuration field | Sets std to :array&lt;float, 8&gt; init_pos{};. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | // target pos | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | std::array&lt;float, 8&gt; target_pos = {0.1f, -1.5,  0.0, -0.2, | Configuration field | Sets std to :array&lt;float, 8&gt; target_pos = {0.1f, -1.5, 0.0, -0.2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | 0.1f, 1.5, 0.f, 0.2}; | Statement / continuation | Contributes 0.1f, 1.5, 0.f, 0.2}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | // wait for init | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 62 | std::cout &lt;&lt; "Press ENTER to init arms ..."; | Configuration field | Sets std to :cout &lt;&lt; "Press ENTER to init arms ...";. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | std::cin.get(); | Configuration field | Sets std to :cin.get();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | // set init pos | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | std::cout &lt;&lt; "Initailizing arms ..."; | Configuration field | Sets std to :cout &lt;&lt; "Initailizing arms ...";. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | float init_time = 5.0f; | Statement / continuation | Contributes float init_time = 5.0f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | int init_time_steps = static_cast&lt;int&gt;(init_time / control_dt); | Statement / continuation | Contributes int init_time_steps = static_cast&lt;int&gt;(init_time / control_dt); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | for (size_t i = 0; i &lt; booster::robot::b1::kJointCnt; i++) { | Statement / continuation | Contributes for (size_t i = 0; i &lt; booster::robot::b1::kJointCnt; i++) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | booster_interface::msg::MotorCmd motor_cmd; | Configuration field | Sets booster_interface to :msg::MotorCmd motor_cmd;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | msg.motor_cmd().push_back(motor_cmd); | Statement / continuation | Contributes msg.motor_cmd().push_back(motor_cmd); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | for (int i = 0; i &lt; init_time_steps; ++i) { | Statement / continuation | Contributes for (int i = 0; i &lt; init_time_steps; ++i) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | // increase weight | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | weight += weight_margin; | Statement / continuation | Contributes weight += weight_margin; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | weight = std::clamp(weight, 0.f, 0.5f); | Configuration field | Sets weight to std::clamp(weight, 0.f, 0.5f);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | std::cout &lt;&lt; weight &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; weight &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | // set control joints | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | for (int j = 0; j &lt; init_pos.size(); ++j) { | Statement / continuation | Contributes for (int j = 0; j &lt; init_pos.size(); ++j) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | msg.motor_cmd().at(int(arm_joints.at(j))).q(init_pos.at(j)); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).q(init_pos.at(j)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | msg.motor_cmd().at(int(arm_joints.at(j))).dq(dq); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).dq(dq); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | msg.motor_cmd().at(int(arm_joints.at(j))).kp(kp); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).kp(kp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | msg.motor_cmd().at(int(arm_joints.at(j))).kd(kd); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).kd(kd); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | msg.motor_cmd().at(int(arm_joints.at(j))).tau(tau_ff); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).tau(tau_ff); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | msg.motor_cmd().at(int(arm_joints.at(j))).weight(weight); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).weight(weight); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | // send dds msg | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 92 | arm_sdk_publisher-&gt;Write(&msg); | Statement / continuation | Contributes arm_sdk_publisher-&gt;Write(&msg); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | // sleep | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 95 | std::this_thread::sleep_for(sleep_time); | Configuration field | Sets std to :this_thread::sleep_for(sleep_time);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | std::cout &lt;&lt; "Done!" &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Done!" &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | // wait for control | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 | std::cout &lt;&lt; "Press ENTER to start arm ctrl ..." &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Press ENTER to start arm ctrl ..." &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | std::cin.get(); | Configuration field | Sets std to :cin.get();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | // start control | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | std::cout &lt;&lt; "Start arm ctrl!" &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Start arm ctrl!" &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | float period = 5.f; | Statement / continuation | Contributes float period = 5.f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | int num_time_steps = static_cast&lt;int&gt;(period / control_dt); | Statement / continuation | Contributes int num_time_steps = static_cast&lt;int&gt;(period / control_dt); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | std::array&lt;float, 8&gt; current_jpos_des{}; | Configuration field | Sets std to :array&lt;float, 8&gt; current_jpos_des{};. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | // lift arms up | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 112 | for (int i = 0; i &lt; num_time_steps; ++i) { | Statement / continuation | Contributes for (int i = 0; i &lt; num_time_steps; ++i) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | // update jpos des | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 114 | for (int j = 0; j &lt; init_pos.size(); ++j) { | Statement / continuation | Contributes for (int j = 0; j &lt; init_pos.size(); ++j) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | current_jpos_des.at(j) += | Statement / continuation | Contributes current_jpos_des.at(j) += to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | std::clamp(target_pos.at(j) - current_jpos_des.at(j), | Configuration field | Sets std to :clamp(target_pos.at(j) - current_jpos_des.at(j),. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | -max_joint_delta, max_joint_delta); | Statement / continuation | Contributes -max_joint_delta, max_joint_delta); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | // set control joints | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 121 | for (int j = 0; j &lt; init_pos.size(); ++j) { | Statement / continuation | Contributes for (int j = 0; j &lt; init_pos.size(); ++j) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | msg.motor_cmd().at(int(arm_joints.at(j))).q(current_jpos_des.at(j)); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).q(current_jpos_des.at(j)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | msg.motor_cmd().at(int(arm_joints.at(j))).dq(dq); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).dq(dq); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | msg.motor_cmd().at(int(arm_joints.at(j))).kp(kp); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).kp(kp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | msg.motor_cmd().at(int(arm_joints.at(j))).kd(kd); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).kd(kd); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | msg.motor_cmd().at(int(arm_joints.at(j))).tau(tau_ff); | Statement / continuation | Contributes msg.motor_cmd().at(int(arm_joints.at(j))).tau(tau_ff); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | // send dds msg | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 130 | arm_sdk_publisher-&gt;Write(&msg); | Statement / continuation | Contributes arm_sdk_publisher-&gt;Write(&msg); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | // sleep | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 133 | std::this_thread::sleep_for(sleep_time); | Configuration field | Sets std to :this_thread::sleep_for(sleep_time);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | std::cout &lt;&lt; "Done!" &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Done!" &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | return 0; | Statement / continuation | Contributes return 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

