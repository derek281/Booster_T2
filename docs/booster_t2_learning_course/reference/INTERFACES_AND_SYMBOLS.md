# Interfaces and symbols

This static inventory covers the workspace source. The Python definition list comes from the syntax tree, while C++ declarations and endpoint candidates use source searches. Follow dynamic names, remaps, macros, nested calls and conditional execution in the linked file. Exact resolved interfaces are established by the active ROS graph.

## json.hpp

[Booster_T2/ros2_ws/src/booster_ros2_interface/include/booster_interface/booster_interface/third_party/nlohmann_json/json.hpp](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/include/booster_interface/booster_interface/third_party/nlohmann_json/json.hpp)

| Line | Kind | Evidence |

|---:|---|---|

| 270 | Source symbol | `void operator=(nonesuch const&) = delete;` |
| 271 | Source symbol | `void operator=(nonesuch&&) = delete;` |
| 275 | Source symbol | `class AlwaysVoid,` |
| 2589 | Source symbol | `class StringType, class BooleanType, class NumberIntegerType, \` |
| 2590 | Source symbol | `class NumberUnsignedType, class NumberFloatType,              \` |
| 2593 | Source symbol | `class BinaryType>` |
| 2989 | Source symbol | `static void unescape(StringType& s)` |
| 3385 | Source symbol | `class StringType = std::string, class BooleanType = bool,` |
| 3386 | Source symbol | `class NumberIntegerType = std::int64_t,` |
| 3387 | Source symbol | `class NumberUnsignedType = std::uint64_t,` |
| 3388 | Source symbol | `class NumberFloatType = double,` |
| 3392 | Source symbol | `class BinaryType = std::vector<std::uint8_t>>` |
| 3393 | Source symbol | `class basic_json;` |
| 3398 | Source symbol | `class json_pointer;` |
| 3465 | Source symbol | `class json_ref;` |
| 4300 | Source symbol | `class exception : public std::exception` |
| 4398 | Source symbol | `class parse_error : public exception` |
| 4451 | Source symbol | `class invalid_iterator : public exception` |
| 4469 | Source symbol | `class type_error : public exception` |
| 4486 | Source symbol | `class out_of_range : public exception` |
| 4503 | Source symbol | `class other_error : public exception` |
| 4607 | Source symbol | `void get_arithmetic_value(const BasicJsonType& j, ArithmeticType& val)` |
| 5108 | Source symbol | `void int_to_string( string_type& target, std::size_t value )` |
| 5180 | Source symbol | `bool operator==(const iteration_proxy_value& o) const` |
| 5186 | Source symbol | `bool operator!=(const iteration_proxy_value& o) const` |
| 5300 | Source symbol | `class tuple_size<::nlohmann::detail::iteration_proxy_value<IteratorType>>` |
| 5304 | Source symbol | `class tuple_element<N, ::nlohmann::detail::iteration_proxy_value<IteratorType >>` |
| 5354 | Source symbol | `static void construct(BasicJsonType& j, typename BasicJsonType::boolean_t b) noexcept` |
| 5367 | Source symbol | `static void construct(BasicJsonType& j, const typename BasicJsonType::string_t& s)` |
| 5376 | Source symbol | `static void construct(BasicJsonType& j, typename BasicJsonType::string_t&& s)` |
| 5387 | Source symbol | `static void construct(BasicJsonType& j, const CompatibleStringType& str)` |
| 5400 | Source symbol | `static void construct(BasicJsonType& j, const typename BasicJsonType::binary_t& b)` |
| 5409 | Source symbol | `static void construct(BasicJsonType& j, typename BasicJsonType::binary_t&& b)` |
| 5422 | Source symbol | `static void construct(BasicJsonType& j, typename BasicJsonType::number_float_t val) noexcept` |
| 5435 | Source symbol | `static void construct(BasicJsonType& j, typename BasicJsonType::number_unsigned_t val) noexcept` |
| 5448 | Source symbol | `static void construct(BasicJsonType& j, typename BasicJsonType::number_integer_t val) noexcept` |
| 5461 | Source symbol | `static void construct(BasicJsonType& j, const typename BasicJsonType::array_t& arr)` |
| 5471 | Source symbol | `static void construct(BasicJsonType& j, typename BasicJsonType::array_t&& arr)` |
| 5483 | Source symbol | `static void construct(BasicJsonType& j, const CompatibleArrayType& arr)` |
| 5496 | Source symbol | `static void construct(BasicJsonType& j, const std::vector<bool>& arr)` |
| 5512 | Source symbol | `static void construct(BasicJsonType& j, const std::valarray<T>& arr)` |
| 5531 | Source symbol | `static void construct(BasicJsonType& j, const typename BasicJsonType::object_t& obj)` |
| 5541 | Source symbol | `static void construct(BasicJsonType& j, typename BasicJsonType::object_t&& obj)` |
| 5552 | Source symbol | `static void construct(BasicJsonType& j, const CompatibleObjectType& obj)` |
| 5819 | Source symbol | `class byte_container_with_subtype : public BinaryType` |
| 5854 | Source symbol | `bool operator==(const byte_container_with_subtype& rhs) const` |
| 5860 | Source symbol | `bool operator!=(const byte_container_with_subtype& rhs) const` |
| 5867 | Source symbol | `void set_subtype(subtype_type subtype_) noexcept` |
| 5889 | Source symbol | `void clear_subtype() noexcept` |
| 6114 | Source symbol | `class file_input_adapter` |
| 6153 | Source symbol | `class input_stream_adapter` |
| 6208 | Source symbol | `class iterator_input_adapter` |
| 6236 | Source symbol | `bool empty() const` |
| 6250 | Source symbol | `static void fill_buffer(BaseInputAdapter& input,` |
| 6308 | Source symbol | `static void fill_buffer(BaseInputAdapter& input,` |
| 6368 | Source symbol | `class wide_string_input_adapter` |
| 6397 | Source symbol | `void fill_buffer()` |
| 6534 | Source symbol | `class span_input_adapter` |
| 6730 | Source symbol | `class json_sax_dom_parser` |
| 6755 | Source symbol | `bool null()` |
| 6761 | Source symbol | `bool boolean(bool val)` |
| 6767 | Source symbol | `bool number_integer(number_integer_t val)` |
| 6773 | Source symbol | `bool number_unsigned(number_unsigned_t val)` |
| 6779 | Source symbol | `bool number_float(number_float_t val, const string_t& /*unused*/)` |
| 6785 | Source symbol | `bool string(string_t& val)` |
| 6791 | Source symbol | `bool binary(binary_t& val)` |
| 6797 | Source symbol | `bool start_object(std::size_t len)` |
| 6809 | Source symbol | `bool key(string_t& val)` |
| 6819 | Source symbol | `bool end_object()` |
| 6829 | Source symbol | `bool start_array(std::size_t len)` |
| 6841 | Source symbol | `bool end_array()` |
| 6852 | Source symbol | `bool parse_error(std::size_t /*unused*/, const std::string& /*unused*/,` |
| 6913 | Source symbol | `class json_sax_dom_callback_parser` |
| 6939 | Source symbol | `bool null()` |
| 6945 | Source symbol | `bool boolean(bool val)` |
| 6951 | Source symbol | `bool number_integer(number_integer_t val)` |
| 6957 | Source symbol | `bool number_unsigned(number_unsigned_t val)` |
| 6963 | Source symbol | `bool number_float(number_float_t val, const string_t& /*unused*/)` |
| 6969 | Source symbol | `bool string(string_t& val)` |
| 6975 | Source symbol | `bool binary(binary_t& val)` |
| 6981 | Source symbol | `bool start_object(std::size_t len)` |
| 6999 | Source symbol | `bool key(string_t& val)` |
| 7016 | Source symbol | `bool end_object()` |
| 7052 | Source symbol | `bool start_array(std::size_t len)` |
| 7069 | Source symbol | `bool end_array()` |
| 7102 | Source symbol | `bool parse_error(std::size_t /*unused*/, const std::string& /*unused*/,` |
| 7220 | Source symbol | `class json_sax_acceptor` |
| 7229 | Source symbol | `bool null()` |
| 7234 | Source symbol | `bool boolean(bool /*unused*/)` |
| 7239 | Source symbol | `bool number_integer(number_integer_t /*unused*/)` |
| 7244 | Source symbol | `bool number_unsigned(number_unsigned_t /*unused*/)` |
| 7249 | Source symbol | `bool number_float(number_float_t /*unused*/, const string_t& /*unused*/)` |
| 7254 | Source symbol | `bool string(string_t& /*unused*/)` |
| 7259 | Source symbol | `bool binary(binary_t& /*unused*/)` |
| 7264 | Source symbol | `bool start_object(std::size_t /*unused*/ = static_cast<std::size_t>(-1))` |
| 7269 | Source symbol | `bool key(string_t& /*unused*/)` |
| 7274 | Source symbol | `bool end_object()` |
| 7279 | Source symbol | `bool start_array(std::size_t /*unused*/ = static_cast<std::size_t>(-1))` |
| 7284 | Source symbol | `bool end_array()` |
| 7289 | Source symbol | `bool parse_error(std::size_t /*unused*/, const std::string& /*unused*/, const detail::exception& /*unused*/)` |
| 7335 | Source symbol | `class lexer_base` |
| 7412 | Source symbol | `class lexer : public lexer_base<BasicJsonType>` |
| 7470 | Source symbol | `int get_codepoint()` |
| 7518 | Source symbol | `bool next_byte_in_range(std::initializer_list<char_int_type> ranges)` |
| 8145 | Source symbol | `bool scan_comment()` |
| 8213 | Source symbol | `static void strtof(float& f, const char* str, char** endptr) noexcept` |
| 8219 | Source symbol | `static void strtof(double& f, const char* str, char** endptr) noexcept` |
| 8225 | Source symbol | `static void strtof(long double& f, const char* str, char** endptr) noexcept` |
| 8621 | Source symbol | `void reset() noexcept` |
| 8675 | Source symbol | `void unget()` |
| 8702 | Source symbol | `void add(char_int_type c)` |
| 8787 | Source symbol | `bool skip_bom()` |
| 8801 | Source symbol | `void skip_whitespace()` |
| 9141 | Source symbol | `class binary_reader` |
| 9179 | Source symbol | `bool sax_parse(const input_format_t format,` |
| 9242 | Source symbol | `bool parse_bson_internal()` |
| 9267 | Source symbol | `bool get_bson_cstr(string_t& result)` |
| 9297 | Source symbol | `bool get_bson_string(const NumberType len, string_t& result)` |
| 9319 | Source symbol | `bool get_bson_binary(const NumberType len, binary_t& result)` |
| 9346 | Source symbol | `bool parse_bson_element_internal(const char_int_type element_type,` |
| 9426 | Source symbol | `bool parse_bson_element_list(const bool is_array)` |
| 9464 | Source symbol | `bool parse_bson_array()` |
| 9494 | Source symbol | `bool parse_cbor_internal(const bool get_char,` |
| 9985 | Source symbol | `bool get_cbor_string(string_t& result)` |
| 10081 | Source symbol | `bool get_cbor_binary(binary_t& result)` |
| 10176 | Source symbol | `bool get_cbor_array(const std::size_t len,` |
| 10214 | Source symbol | `bool get_cbor_object(const std::size_t len,` |
| 10270 | Source symbol | `bool parse_msgpack_internal()` |
| 10651 | Source symbol | `bool get_msgpack_string(string_t& result)` |
| 10734 | Source symbol | `bool get_msgpack_binary(binary_t& result)` |
| 10845 | Source symbol | `bool get_msgpack_array(const std::size_t len)` |
| 10867 | Source symbol | `bool get_msgpack_object(const std::size_t len)` |
| 10904 | Source symbol | `bool parse_ubjson_internal(const bool get_char = true)` |
| 10923 | Source symbol | `bool get_ubjson_string(string_t& result, const bool get_char = true)` |
| 11018 | Source symbol | `bool get_ubjson_ndarray_size(std::vector<size_t>& dim)` |
| 11083 | Source symbol | `bool get_ubjson_size_value(std::size_t& result, bool& is_ndarray, char_int_type prefix = 0)` |
| 11306 | Source symbol | `bool get_ubjson_size_type(std::pair<std::size_t, char_int_type>& result, bool inside_ndarray = false)` |
| 11342 | Source symbol | `bool is_error = get_ubjson_size_value(result.first, is_ndarray);` |
| 11357 | Source symbol | `bool is_error = get_ubjson_size_value(result.first, is_ndarray);` |
| 11373 | Source symbol | `bool get_ubjson_value(const char_int_type prefix)` |
| 11556 | Source symbol | `bool get_ubjson_array()` |
| 11664 | Source symbol | `bool get_ubjson_object()` |
| 11747 | Source symbol | `bool get_ubjson_high_precision_number()` |
| 11862 | Source symbol | `bool get_number(const input_format_t format, NumberType& result)` |
| 11905 | Source symbol | `bool get_string(const input_format_t format,` |
| 11938 | Source symbol | `bool get_binary(const input_format_t format,` |
| 11962 | Source symbol | `bool unexpect_eof(const input_format_t format, const char* context) const` |
| 12158 | Source symbol | `class parser` |
| 12191 | Source symbol | `void parse(const bool strict, BasicJsonType& result)` |
| 12251 | Source symbol | `bool accept(const bool strict = true)` |
| 12259 | Source symbol | `bool sax_parse(SAX* sax, const bool strict = true)` |
| 12278 | Source symbol | `bool sax_parse_internal(SAX* sax)` |
| 12650 | Source symbol | `class primitive_iterator_t` |
| 12668 | Source symbol | `void set_begin() noexcept` |
| 12674 | Source symbol | `void set_end() noexcept` |
| 12833 | Source symbol | `class iter_impl // NOLINT(cppcoreguidelines-special-member-functions,hicpp-special-member-functions)` |
| 12983 | Source symbol | `void set_begin() noexcept` |
| 13027 | Source symbol | `void set_end() noexcept` |
| 13255 | Source symbol | `bool operator==(const IterImpl& other) const` |
| 13291 | Source symbol | `bool operator!=(const IterImpl& other) const` |
| 13300 | Source symbol | `bool operator<(const iter_impl& other) const` |
| 13335 | Source symbol | `bool operator<=(const iter_impl& other) const` |
| 13344 | Source symbol | `bool operator>(const iter_impl& other) const` |
| 13353 | Source symbol | `bool operator>=(const iter_impl& other) const` |
| 13586 | Source symbol | `class json_reverse_iterator : public std::reverse_iterator<Base>` |
| 13716 | Source symbol | `class json_pointer` |
| 13840 | Source symbol | `void pop_back()` |
| 13864 | Source symbol | `void push_back(const string_t& token)` |
| 13871 | Source symbol | `void push_back(string_t&& token)` |
| 13878 | Source symbol | `bool empty() const noexcept` |
| 14259 | Source symbol | `bool contains(const BasicJsonType* ptr) const` |
| 14416 | Source symbol | `static void flatten(const string_t& reference_string,` |
| 14535 | Source symbol | `bool operator==(const json_pointer<RefStringTypeRhs>& rhs) const noexcept` |
| 14543 | Source symbol | `bool operator==(const string_t& rhs) const` |
| 14695 | Source symbol | `class json_ref` |
| 14839 | Source symbol | `class output_vector_adapter : public output_adapter_protocol<CharType>` |
| 14846 | Source symbol | `void write_character(CharType c) override` |
| 14852 | Source symbol | `void write_characters(const CharType* s, std::size_t length) override` |
| 14864 | Source symbol | `class output_stream_adapter : public output_adapter_protocol<CharType>` |
| 14871 | Source symbol | `void write_character(CharType c) override` |
| 14877 | Source symbol | `void write_characters(const CharType* s, std::size_t length) override` |
| 14889 | Source symbol | `class output_string_adapter : public output_adapter_protocol<CharType>` |
| 14896 | Source symbol | `void write_character(CharType c) override` |
| 14902 | Source symbol | `void write_characters(const CharType* s, std::size_t length) override` |
| 14912 | Source symbol | `class output_adapter` |
| 14954 | Source symbol | `class binary_writer` |
| 14975 | Source symbol | `void write_bson(const BasicJsonType& j)` |
| 15004 | Source symbol | `void write_cbor(const BasicJsonType& j)` |
| 15328 | Source symbol | `void write_msgpack(const BasicJsonType& j)` |
| 15654 | Source symbol | `void write_ubjson(const BasicJsonType& j, const bool use_count,` |
| 15890 | Source symbol | `void write_bson_entry_header(const string_t& name,` |
| 15902 | Source symbol | `void write_bson_boolean(const string_t& name,` |
| 15912 | Source symbol | `void write_bson_double(const string_t& name,` |
| 15930 | Source symbol | `void write_bson_string(const string_t& name,` |
| 15944 | Source symbol | `void write_bson_null(const string_t& name)` |
| 15962 | Source symbol | `void write_bson_integer(const string_t& name,` |
| 15990 | Source symbol | `void write_bson_unsigned(const string_t& name,` |
| 16012 | Source symbol | `void write_bson_object_entry(const string_t& name,` |
| 16045 | Source symbol | `void write_bson_array(const string_t& name,` |
| 16064 | Source symbol | `void write_bson_binary(const string_t& name,` |
| 16127 | Source symbol | `void write_bson_element(const string_t& name,` |
| 16189 | Source symbol | `void write_bson_object(const typename BasicJsonType::object_t& value)` |
| 16236 | Source symbol | `void write_number_with_ubjson_prefix(const NumberType n,` |
| 16250 | Source symbol | `void write_number_with_ubjson_prefix(const NumberType n,` |
| 16338 | Source symbol | `void write_number_with_ubjson_prefix(const NumberType n,` |
| 16533 | Source symbol | `bool write_bjdata_ndarray(const typename BasicJsonType::object_t& value, const bool use_count, const bool use_type)` |
| 16660 | Source symbol | `void write_number(const NumberType n, const bool OutputIsLittleEndian = false)` |
| 16676 | Source symbol | `void write_compact_float(const number_float_t n, detail::input_format_t format)` |
| 17671 | Source symbol | `void grisu2(char* buf, int& len, int& decimal_exponent, FloatType value)` |
| 17935 | Source symbol | `class serializer` |
| 17991 | Source symbol | `void dump(const BasicJsonType& val,` |
| 18275 | Source symbol | `void dump_escaped(const string_t& s, const bool ensure_ascii)` |
| 18572 | Source symbol | `bool is_negative_number(NumberType x)` |
| 18578 | Source symbol | `bool is_negative_number(NumberType /*unused*/)` |
| 18598 | Source symbol | `void dump_integer(NumberType x)` |
| 18683 | Source symbol | `void dump_float(number_float_t x)` |
| 18704 | Source symbol | `void dump_float(number_float_t x, std::true_type /*is_ieee_single_or_double*/)` |
| 18712 | Source symbol | `void dump_float(number_float_t x, std::false_type /*is_ieee_single_or_double*/)` |
| 18908 | Source symbol | `class Allocator = std::allocator<std::pair<const Key, T>>>` |
| 19227 | Source symbol | `void insert(InputIt first, InputIt last)` |
| 19273 | Source symbol | `class basic_json // NOLINT(cppcoreguidelines-special-member-functions,hicpp-special-member-functions)` |
| 19732 | Source symbol | `void destroy(value_t t)` |
| 19850 | Source symbol | `void assert_invariant(bool check_parents = true) const noexcept` |
| 19871 | Source symbol | `void set_parents()` |
| 20076 | Source symbol | `bool is_an_object = std::all_of(init.begin(), init.end(),` |
| 21788 | Source symbol | `void erase(const size_type idx)` |
| 21896 | Source symbol | `bool contains(const typename object_t::key_type& key) const` |
| 21905 | Source symbol | `bool contains(KeyType && key) const` |
| 21912 | Source symbol | `bool contains(const json_pointer& ptr) const` |
| 21919 | Source symbol | `bool contains(const typename ::nlohmann::json_pointer<BasicJsonType>& ptr) const` |
| 22075 | Source symbol | `bool empty() const noexcept` |
| 22197 | Source symbol | `void clear() noexcept` |
| 22258 | Source symbol | `void push_back(basic_json&& val)` |
| 22291 | Source symbol | `void push_back(const basic_json& val)` |
| 22323 | Source symbol | `void push_back(const typename object_t::value_type& val)` |
| 22354 | Source symbol | `void push_back(initializer_list_t init)` |
| 22553 | Source symbol | `void insert(const_iterator first, const_iterator last)` |
| 22578 | Source symbol | `void update(const_reference j, bool merge_objects = false)` |
| 22585 | Source symbol | `void update(const_iterator first, const_iterator last, bool merge_objects = false)` |
| 22632 | Source symbol | `void swap(reference other) noexcept (` |
| 22661 | Source symbol | `void swap(array_t& other) // NOLINT(bugprone-exception-escape)` |
| 22677 | Source symbol | `void swap(object_t& other) // NOLINT(bugprone-exception-escape)` |
| 22693 | Source symbol | `void swap(string_t& other) // NOLINT(bugprone-exception-escape)` |
| 22709 | Source symbol | `void swap(binary_t& other) // NOLINT(bugprone-exception-escape)` |
| 22725 | Source symbol | `void swap(typename binary_t::container_type& other) // NOLINT(bugprone-exception-escape)` |
| 22827 | Source symbol | `static bool compares_unordered(const_reference lhs, const_reference rhs, bool inverse = false) noexcept` |
| 22843 | Source symbol | `bool compares_unordered(const_reference rhs, bool inverse = false) const noexcept` |
| 22852 | Source symbol | `bool operator==(const_reference rhs) const noexcept` |
| 22869 | Source symbol | `bool operator==(ScalarType rhs) const noexcept` |
| 22876 | Source symbol | `bool operator!=(const_reference rhs) const noexcept` |
| 22914 | Source symbol | `bool operator<=(const_reference rhs) const noexcept` |
| 22927 | Source symbol | `bool operator<=(ScalarType rhs) const noexcept` |
| 22935 | Source symbol | `bool operator>=(const_reference rhs) const noexcept` |
| 22948 | Source symbol | `bool operator>=(ScalarType rhs) const noexcept` |
| 23226 | Source symbol | `static bool accept(InputType&& i,` |
| 23235 | Source symbol | `static bool accept(IteratorType first, IteratorType last,` |
| 23243 | Source symbol | `static bool accept(detail::span_input_adapter&& i,` |
| 23253 | Source symbol | `static bool sax_parse(InputType&& i, SAX* sax,` |
| 23268 | Source symbol | `static bool sax_parse(IteratorType first, IteratorType last, SAX* sax,` |
| 23287 | Source symbol | `static bool sax_parse(detail::span_input_adapter&& i, SAX* sax,` |
| 23391 | Source symbol | `static void to_cbor(const basic_json& j, detail::output_adapter<std::uint8_t> o)` |
| 23398 | Source symbol | `static void to_cbor(const basic_json& j, detail::output_adapter<char> o)` |
| 23414 | Source symbol | `static void to_msgpack(const basic_json& j, detail::output_adapter<std::uint8_t> o)` |
| 23421 | Source symbol | `static void to_msgpack(const basic_json& j, detail::output_adapter<char> o)` |
| 23439 | Source symbol | `static void to_ubjson(const basic_json& j, detail::output_adapter<std::uint8_t> o,` |
| 23447 | Source symbol | `static void to_ubjson(const basic_json& j, detail::output_adapter<char> o,` |
| 23466 | Source symbol | `static void to_bjdata(const basic_json& j, detail::output_adapter<std::uint8_t> o,` |
| 23474 | Source symbol | `static void to_bjdata(const basic_json& j, detail::output_adapter<char> o,` |
| 23491 | Source symbol | `static void to_bson(const basic_json& j, detail::output_adapter<std::uint8_t> o)` |
| 23498 | Source symbol | `static void to_bson(const basic_json& j, detail::output_adapter<char> o)` |
| 23846 | Source symbol | `void patch_inplace(const basic_json& json_patch)` |
| 24269 | Source symbol | `void merge_patch(const basic_json& apply_patch)` |
| 24357 | Source symbol | `bool operator()(::nlohmann::detail::value_t lhs,` |

## BoosterApiReqMsg.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/BoosterApiReqMsg.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/BoosterApiReqMsg.msg)

- Line 1: `int64 api_id`
- Line 2: `string body`

## BoosterApiRespMsg.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/BoosterApiRespMsg.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/BoosterApiRespMsg.msg)

- Line 1: `int64 status`
- Line 2: `string body`

## ButtonEventMsg.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/ButtonEventMsg.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/ButtonEventMsg.msg)

- Line 2: `int8 PRESS_DOWN=0`
- Line 3: `int8 PRESS_UP=1`
- Line 4: `int8 SINGLE_CLICK=0`
- Line 5: `int8 DOUBLE_CLICK=1`
- Line 6: `int8 TRIPLE_CLICK=0`
- Line 7: `int8 LONG_PRESS_START=1`
- Line 8: `int8 LONG_PRESS_HOLD=0`
- Line 9: `int8 LONG_PRESS_END=1`
- Line 13: `int8 event`
- Line 14: `int32 button`

## FallDownState.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/FallDownState.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/FallDownState.msg)

- Line 1: `uint32 IS_READY=0`
- Line 2: `uint32 IS_FALLING=1`
- Line 3: `uint32 HAS_FALLEN=2`
- Line 4: `uint32 IS_GETTING_UP=3`
- Line 6: `uint32 fall_down_state`
- Line 7: `bool is_recovery_available`

## HandActionStatus.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/HandActionStatus.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/HandActionStatus.msg)

- Line 1: `uint32 hand_action`

## HandCommand.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/HandCommand.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/HandCommand.msg)

- Line 1: `HandParam[] hand_param`
- Line 2: `int32 force_mode`
- Line 3: `int32 hand_index`
- Line 4: `int32 hand_type`

## HandDdsMsg.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/HandDdsMsg.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/HandDdsMsg.msg)

- Line 1: `HandCommand[] hands_vec`

## HandParam.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/HandParam.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/HandParam.msg)

- Line 1: `int32 angle`
- Line 2: `int32 force`
- Line 3: `int32 speed`
- Line 4: `int32 seq`

## ImuState.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/ImuState.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/ImuState.msg)

- Line 2: `float32[3] rpy`
- Line 4: `float32[3] gyro`
- Line 6: `float32[3] acc`

## LowCmd.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/LowCmd.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/LowCmd.msg)

- Line 2: `int8 CMD_TYPE_PARALLEL=0`
- Line 3: `int8 CMD_TYPE_SERIAL=1`
- Line 7: `int8 cmd_type`
- Line 8: `MotorCmd[] motor_cmd`

## LowState.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/LowState.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/LowState.msg)

- Line 1: `ImuState imu_state`
- Line 2: `MotorState[] motor_state_parallel`
- Line 3: `MotorState[] motor_state_serial`

## MotorCmd.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/MotorCmd.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/MotorCmd.msg)

- Line 1: `int8 mode`
- Line 2: `float32 q`
- Line 3: `float32 dq`
- Line 4: `float32 tau`
- Line 5: `float32 kp`
- Line 6: `float32 kd`
- Line 7: `float32 weight`

## MotorState.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/MotorState.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/MotorState.msg)

- Line 1: `int8 mode`
- Line 2: `float32 q`
- Line 3: `float32 dq`
- Line 4: `float32 ddq`
- Line 5: `float32 tau_est`
- Line 7: `int8 temperature`
- Line 9: `uint32 lost`
- Line 11: `uint32[2] reserve`

## Odometer.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/Odometer.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/Odometer.msg)

- Line 1: `float32 x`
- Line 2: `float32 y`
- Line 3: `float32 theta`

## ProneBodyControlStatus.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/ProneBodyControlStatus.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/ProneBodyControlStatus.msg)

- Line 1: `int32 posture`

## RawBytesMsg.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/RawBytesMsg.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/RawBytesMsg.msg)

- Line 1: `char[] msg`

## RemoteControllerState.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/RemoteControllerState.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/RemoteControllerState.msg)

- Line 1: `uint32 event  # SDL_EventType, value reference from SDL2/SDL_events.h`
- Line 2: `float32 lx # left stick horizontal direction, push left to -1, push right to 1`
- Line 3: `float32 ly # left stick vertical direction, push front to -1, push back to 1`
- Line 4: `float32 rx # right stick horizontal direction, push left to -1, push right to 1`
- Line 5: `float32 ry # right stick vertical direction, push front to -1, push back to 1`
- Line 6: `bool a`
- Line 7: `bool b`
- Line 8: `bool x`
- Line 9: `bool y`
- Line 10: `bool lb`
- Line 11: `bool rb`
- Line 12: `bool lt`
- Line 13: `bool rt`
- Line 14: `bool ls`
- Line 15: `bool rs`
- Line 16: `bool back`
- Line 17: `bool start`
- Line 19: `bool hat_c # Hat centered`
- Line 20: `bool hat_u # Hat up`
- Line 21: `bool hat_d # Hat down`
- Line 22: `bool hat_l # Hat left`
- Line 23: `bool hat_r # Hat right`
- Line 24: `bool hat_lu # Hat left up`
- Line 25: `bool hat_ld # Hat left down`
- Line 26: `bool hat_ru # Hat right up`
- Line 27: `bool hat_rd # Hat right down`
- Line 28: `uint8 hat_pos # Hat position, value reference from SDL2/SDL_joystick.h`

## RobotReplayTrajID.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/RobotReplayTrajID.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/RobotReplayTrajID.msg)

- Line 1: `string id`

## RobotStatesMsg.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/RobotStatesMsg.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/RobotStatesMsg.msg)

- Line 3: `int32 current_mode`
- Line 4: `int32 current_body_control`
- Line 5: `int32[] current_actions`

## Subtitle.msg

[Booster_T2/ros2_ws/src/booster_ros2_interface/msg/Subtitle.msg](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/msg/Subtitle.msg)

- Line 1: `string magic_number`
- Line 2: `string text`
- Line 3: `string language`
- Line 4: `string user_id  # Indicates the source of the subtitle. If it's from the robot, it will be the fixed value "BoosterRobot". Otherwise, it represents a human and may be a random string.`
- Line 5: `int32 seq  # subtitle sequence`
- Line 6: `bool definite  # Indicates whether the subtitle is a complete sentence.`
- Line 7: `bool paragraph  # Indicates whether the subtitle is a complete paragraph.`
- Line 8: `int32 round_id`

## AgentService.srv

[Booster_T2/ros2_ws/src/booster_ros2_interface/srv/AgentService.srv](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/srv/AgentService.srv)

- Line 1: `string body`
- Line 2: `---`
- Line 3: `string body`

## RpcService.srv

[Booster_T2/ros2_ws/src/booster_ros2_interface/srv/RpcService.srv](../../../Booster_T2/ros2_ws/src/booster_ros2_interface/srv/RpcService.srv)

- Line 1: `booster_interface/BoosterApiReqMsg msg`
- Line 2: `---`
- Line 3: `booster_interface/BoosterApiRespMsg msg`

## AudioCaptureFrameTopic.idl

[Booster_T2/ros2_ws/src/booster_sdk_msgs/audio/AudioCaptureFrameTopic.idl](../../../Booster_T2/ros2_ws/src/booster_sdk_msgs/audio/AudioCaptureFrameTopic.idl)

- Line 3: `module booster_msgs {`
- Line 4: `module audio {`
- Line 5: `struct AudioCaptureFrameTopic {`
- Line 6: `booster_msgs::audio::AudioTopicHeader header;`
- Line 7: `int64 frame_seq;`
- Line 8: `boolean raw_valid;`
- Line 9: `int32 raw_sample_rate_hz;`
- Line 10: `int32 raw_channels;`
- Line 11: `int32 raw_bits_per_sample;`
- Line 12: `int32 raw_frame_samples_per_channel;`
- Line 13: `sequence<int16> raw_pcm;`
- Line 14: `boolean naec_valid;`
- Line 15: `int32 naec_sample_rate_hz;`
- Line 16: `int32 naec_channels;`
- Line 17: `int32 naec_bits_per_sample;`
- Line 18: `int32 naec_frame_samples_per_channel;`
- Line 19: `sequence<int16> naec_pcm;`
- Line 20: `};`
- Line 21: `};`
- Line 22: `};`

## AudioTopicHeader.idl

[Booster_T2/ros2_ws/src/booster_sdk_msgs/audio/AudioTopicHeader.idl](../../../Booster_T2/ros2_ws/src/booster_sdk_msgs/audio/AudioTopicHeader.idl)

- Line 1: `module booster_msgs {`
- Line 2: `module audio {`
- Line 3: `struct AudioTopicHeader {`
- Line 4: `string client_id;`
- Line 5: `string request_id;`
- Line 6: `uint32 session_type;`
- Line 7: `int64 session_id;`
- Line 8: `int64 timestamp_ms;`
- Line 9: `};`
- Line 10: `};`
- Line 11: `};`

## RpcReqMsg.msg

[Booster_T2/ros2_ws/src/booster_sdk_msgs/msg/RpcReqMsg.msg](../../../Booster_T2/ros2_ws/src/booster_sdk_msgs/msg/RpcReqMsg.msg)

- Line 1: `string uuid`
- Line 2: `string header`
- Line 3: `string body`

## RpcRespMsg.msg

[Booster_T2/ros2_ws/src/booster_sdk_msgs/msg/RpcRespMsg.msg](../../../Booster_T2/ros2_ws/src/booster_sdk_msgs/msg/RpcRespMsg.msg)

- Line 1: `string uuid`
- Line 2: `string header`
- Line 3: `string body`

## input_monitor.py

[Booster_T2/ros2_ws/src/booster_t2_native_adapter/booster_t2_native_adapter/input_monitor.py](../../../Booster_T2/ros2_ws/src/booster_t2_native_adapter/booster_t2_native_adapter/input_monitor.py)

| Line | Kind | Evidence |

|---:|---|---|

| 26 | ROS/API call | `self.base = self.declare_parameter("base_frame", "base_footprint").value` |
| 30 | ROS/API call | `topic = self.declare_parameter(f"{key}_topic", default).value` |
| 32 | ROS/API call | `self.create_subscription(kind, topic, lambda msg, key=key: self.receive(key, msg),` |
| 34 | ROS/API call | `self.publisher = self.create_publisher(DiagnosticArray, "/booster/common/diagnostics", 10)` |
| 38 | ROS/API call | `self.create_timer(1.0, self.report, clock=self.timer_clock)` |
| 80 | ROS/API call | `self.publisher.publish(DiagnosticArray(status=statuses))` |
| 15 | Source symbol | `class InputMonitor` |
| 16 | Source symbol | `def __init__` |
| 40 | Source symbol | `def receive` |
| 49 | Source symbol | `def report` |
| 86 | Source symbol | `def main` |

## debug_image_saver_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/debug_image_saver_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/debug_image_saver_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 30 | ROS/API call | `self.declare_parameter("image_topic", "/perception/debug_image")` |
| 31 | ROS/API call | `self.declare_parameter("output_dir", str(perception_log_dir() / "yolo_debug_images"))` |
| 32 | ROS/API call | `self.declare_parameter("filename_prefix", "yolo_debug")` |
| 33 | ROS/API call | `self.declare_parameter("save_every_n_frames", 1)` |
| 34 | ROS/API call | `self.declare_parameter("max_images", 5)` |
| 54 | ROS/API call | `self.subscription = self.create_subscription(` |
| 16 | Source symbol | `class DebugImageSaverNode` |
| 27 | Source symbol | `def __init__` |
| 68 | Source symbol | `def image_callback` |
| 108 | Source symbol | `def main` |

## extended_camera_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/extended_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/extended_camera_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 81 | ROS/API call | `self.mode = self.declare_parameter("mode", "synthetic").value` |
| 82 | ROS/API call | `self.source = self.declare_parameter("source", "").value` |
| 83 | ROS/API call | `self.width = self.declare_parameter("width", 640).value` |
| 84 | ROS/API call | `self.height = self.declare_parameter("height", 480).value` |
| 85 | ROS/API call | `self.sequence_interval = self.declare_parameter("sequence_interval", 3.0).value` |
| 13 | Source symbol | `class ExtendedCameraNode` |
| 19 | Source symbol | `def __init__` |
| 80 | Source symbol | `def configure_source` |
| 87 | Source symbol | `def load_image` |
| 107 | Source symbol | `def resize_image` |
| 147 | Source symbol | `def load_sequence` |
| 188 | Source symbol | `def generate_sequence_frame` |
| 202 | Source symbol | `def sequence_frame_index` |
| 206 | Source symbol | `def open_video` |
| 268 | Source symbol | `def generate_video_frame` |
| 302 | Source symbol | `def generate_image` |
| 318 | Source symbol | `def destroy_node` |
| 326 | Source symbol | `def main` |

## face_detector_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_detector_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_detector_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 26 | ROS/API call | `self.declare_parameter(` |
| 31 | ROS/API call | `self.declare_parameter(` |
| 36 | ROS/API call | `self.declare_parameter(` |
| 41 | ROS/API call | `self.declare_parameter(` |
| 46 | ROS/API call | `self.declare_parameter(` |
| 51 | ROS/API call | `self.declare_parameter(` |
| 56 | ROS/API call | `self.declare_parameter(` |
| 61 | ROS/API call | `self.declare_parameter(` |
| 66 | ROS/API call | `self.declare_parameter(` |
| 153 | ROS/API call | `self.faces_publisher = self.create_publisher(` |
| 159 | ROS/API call | `self.debug_image_publisher = self.create_publisher(` |
| 169 | ROS/API call | `self.image_subscription = self.create_subscription(` |
| 604 | ROS/API call | `self.faces_publisher.publish(` |
| 715 | ROS/API call | `self.debug_image_publisher.publish(` |
| 17 | Source symbol | `class FaceDetectorNode` |
| 19 | Source symbol | `def __init__` |
| 224 | Source symbol | `def _initialize_detector` |
| 277 | Source symbol | `def _image_callback` |
| 375 | Source symbol | `def _convert_faces` |
| 516 | Source symbol | `def _publish_detections` |
| 612 | Source symbol | `def _publish_debug_image` |
| 730 | Source symbol | `def _log_runtime_status` |
| 756 | Source symbol | `def main` |

## face_enrollment.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_enrollment.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_enrollment.py)

| Line | Kind | Evidence |

|---:|---|---|

| 15 | Source symbol | `def reference_files` |
| 24 | Source symbol | `class FaceSample` |
| 32 | Source symbol | `class PendingFace` |
| 39 | Source symbol | `class FaceEnrollment` |
| 49 | Source symbol | `def __init__` |
| 55 | Source symbol | `def observe` |
| 96 | Source symbol | `def crop` |
| 105 | Source symbol | `def snapshot` |
| 112 | Source symbol | `def validate_name` |
| 127 | Source symbol | `def rename` |
| 134 | Source symbol | `def save` |

## face_environment_probe.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_environment_probe.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_environment_probe.py)

| Line | Kind | Evidence |

|---:|---|---|

| 7 | Source symbol | `def check_module` |
| 30 | Source symbol | `def main` |

## face_playback.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_playback.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_playback.py)

| Line | Kind | Evidence |

|---:|---|---|

| 17 | Source symbol | `class PlaybackWindow` |
| 20 | Source symbol | `def __init__` |
| 135 | Source symbol | `def selection` |
| 140 | Source symbol | `def select_person` |
| 150 | Source symbol | `def update_buttons` |
| 162 | Source symbol | `def request` |
| 173 | Source symbol | `def show_selection` |
| 201 | Source symbol | `def add_thumbnail` |
| 211 | Source symbol | `def update_people` |
| 241 | Source symbol | `def update_frame` |
| 246 | Source symbol | `def draw` |
| 291 | Source symbol | `def draw_badge` |
| 310 | Source symbol | `def candidate` |
| 315 | Source symbol | `def obscured_area` |
| 343 | Source symbol | `def update_status` |
| 358 | Source symbol | `def run_playback` |
| 375 | Source symbol | `def run_ros` |
| 420 | Source symbol | `def update` |

## face_recognition_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 46 | ROS/API call | `self.camera_topic = self.declare_parameter('camera_topic', '/camera/color/image_raw').value` |
| 47 | ROS/API call | `output = self.declare_parameter(` |
| 50 | ROS/API call | `models_dir = self.declare_parameter('models_dir', '').value` |
| 51 | ROS/API call | `gallery_dir = self.declare_parameter('gallery_dir', '').value` |
| 52 | ROS/API call | `expression_model = self.declare_parameter('expression_model', '').value` |
| 53 | ROS/API call | `self.playback = self.declare_parameter('playback', False).value` |
| 54 | ROS/API call | `detection_threshold = self.declare_parameter('detection_threshold', 0.70).value` |
| 55 | ROS/API call | `self.match_threshold = self.declare_parameter('match_threshold', 0.55).value` |
| 85 | ROS/API call | `self.publisher = self.create_publisher(String, output, 10)` |
| 86 | ROS/API call | `self.create_subscription(` |
| 162 | ROS/API call | `"""Recognize faces in a frame and publish them with its source header."""` |
| 223 | ROS/API call | `self.publisher.publish(String(data=json.dumps(payload, separators=(',', ':'))))` |
| 24 | Source symbol | `def expression_result` |
| 41 | Source symbol | `class FaceRecognitionNode` |
| 44 | Source symbol | `def configure` |
| 98 | Source symbol | `def detect` |
| 105 | Source symbol | `def embed` |
| 111 | Source symbol | `def estimate_expression` |
| 119 | Source symbol | `def load_gallery` |
| 144 | Source symbol | `def enroll` |
| 153 | Source symbol | `def rename_identity` |
| 161 | Source symbol | `def on_image` |
| 232 | Source symbol | `def main` |

## fake_camera_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fake_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fake_camera_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 28 | ROS/API call | `self.publisher = self.create_publisher(` |
| 34 | ROS/API call | `self.timer = self.create_timer(` |
| 44 | ROS/API call | `fps = self.declare_parameter("fps", 10.0).value` |
| 45 | ROS/API call | `topic = self.declare_parameter("image_topic", "/camera/image_raw").value` |
| 142 | ROS/API call | `self.publisher.publish(message)` |
| 13 | Source symbol | `class FakeCameraNode` |
| 15 | Source symbol | `def __init__` |
| 43 | Source symbol | `def publisher_parameters` |
| 48 | Source symbol | `def generate_image` |
| 127 | Source symbol | `def publish_image` |
| 147 | Source symbol | `def main` |

## fastener_geometry.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fastener_geometry.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fastener_geometry.py)

| Line | Kind | Evidence |

|---:|---|---|

| 7 | Source symbol | `def measure` |
| 45 | Source symbol | `def separate` |

## fastener_perception_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fastener_perception_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fastener_perception_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 30 | ROS/API call | `color = self.declare_parameter('image_topic', '/boostercamera/head/rgb').value` |
| 31 | ROS/API call | `depth = self.declare_parameter('depth_topic', '/boostercamera/head/depth').value` |
| 32 | ROS/API call | `info = self.declare_parameter(` |
| 35 | ROS/API call | `weights = self.declare_parameter('model_path', '').value` |
| 36 | ROS/API call | `embeddings = self.declare_parameter('prompt_embeddings', '').value` |
| 37 | ROS/API call | `self.device = self.declare_parameter('device', 'cpu').value` |
| 38 | ROS/API call | `self.image_size = self.declare_parameter('image_size', 768).value` |
| 39 | ROS/API call | `self.confidence = self.declare_parameter('confidence', 0.20).value` |
| 40 | ROS/API call | `self.margin = self.declare_parameter('clearance_px', 4).value` |
| 41 | ROS/API call | `self.depth_tolerance = self.declare_parameter('depth_tolerance_m', 0.010).value` |
| 51 | ROS/API call | `self.results = self.create_publisher(String, '/perception/fasteners/results', 10)` |
| 52 | ROS/API call | `self.labels = self.create_publisher(Image, '/perception/fasteners/instances', 10)` |
| 54 | ROS/API call | `self.create_subscription(CameraInfo, info, self.on_camera_info, qos)` |
| 158 | ROS/API call | `self.results.publish(String(data=json.dumps(payload, allow_nan=False)))` |
| 159 | ROS/API call | `self.labels.publish(label_image)` |
| 25 | Source symbol | `class FastenerPerceptionNode` |
| 28 | Source symbol | `def configure` |
| 61 | Source symbol | `def load_model` |
| 88 | Source symbol | `def on_camera_info` |
| 92 | Source symbol | `def infer` |
| 113 | Source symbol | `def on_images` |
| 166 | Source symbol | `def main` |

## human_pose_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/human_pose_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/human_pose_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 47 | ROS/API call | `camera = self.declare_parameter('camera_topic', '/camera/color/image_raw').value` |
| 48 | ROS/API call | `model = self.declare_parameter('model_path', '').value` |
| 49 | ROS/API call | `results = self.declare_parameter('results_topic', RESULTS_TOPIC).value` |
| 50 | ROS/API call | `overlay = self.declare_parameter('overlay_topic', OVERLAY_TOPIC).value` |
| 51 | ROS/API call | `num_poses = self.declare_parameter('num_poses', 1).value` |
| 52 | ROS/API call | `self.visibility = self.declare_parameter('min_visible', 0.5).value` |
| 69 | ROS/API call | `self.results = self.create_publisher(String, results, 10)` |
| 71 | ROS/API call | `self.overlay = self.create_publisher(Image, overlay, image_qos)` |
| 72 | ROS/API call | `self.create_subscription(Image, camera, self.on_image, image_qos)` |
| 116 | ROS/API call | `self.results.publish(String(data=json.dumps(payload, separators=(',', ':'))))` |
| 117 | ROS/API call | `self.overlay.publish(output)` |
| 31 | Source symbol | `def serialize_landmark` |
| 40 | Source symbol | `class HumanPoseNode` |
| 43 | Source symbol | `def configure` |
| 77 | Source symbol | `def on_image` |
| 122 | Source symbol | `def draw` |
| 147 | Source symbol | `def main` |

## image_debug_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_debug_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_debug_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 35 | ROS/API call | `self.declare_parameter("input_topic", "/camera/color/image_raw")` |
| 36 | ROS/API call | `self.declare_parameter("debug_image_topic", "/perception/debug_image")` |
| 52 | ROS/API call | `self.image_sub = self.create_subscription(` |
| 59 | ROS/API call | `self.debug_pub = self.create_publisher(` |
| 137 | ROS/API call | `self.get_logger().error(f"cv_bridge publish error: {error}")` |
| 141 | ROS/API call | `self.debug_pub.publish(debug_msg)` |
| 12 | Source symbol | `class ImageDebugNode` |
| 32 | Source symbol | `def __init__` |
| 73 | Source symbol | `def image_callback` |
| 144 | Source symbol | `def main` |

## image_sequence_camera_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_sequence_camera_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_sequence_camera_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 21 | ROS/API call | `fps = self.declare_parameter("publish_rate_hz", 20.0).value` |
| 22 | ROS/API call | `topic = self.declare_parameter("output_topic", "/camera/color/image_raw").value` |
| 23 | ROS/API call | `frame_id = self.declare_parameter("frame_id", "camera_color_optical_frame").value` |
| 30 | ROS/API call | `self.source = self.declare_parameter(` |
| 33 | ROS/API call | `hold = self.declare_parameter("image_hold_sec", 20.0).value` |
| 11 | Source symbol | `class FakeCameraNode` |
| 16 | Source symbol | `def __init__` |
| 20 | Source symbol | `def publisher_parameters` |
| 28 | Source symbol | `def configure_source` |
| 36 | Source symbol | `def resize_image` |
| 39 | Source symbol | `def sequence_frame_index` |
| 51 | Source symbol | `def main` |

## object_detection_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/object_detection_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/object_detection_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 36 | ROS/API call | `self.declare_parameter("model_path", str(package_share() / "models/yolo26m-objv1-150.pt"))` |
| 37 | ROS/API call | `self.declare_parameter("input_image_topic", "/camera/color/image_raw")` |
| 38 | ROS/API call | `self.declare_parameter("objects_topic", "/perception/objects")` |
| 39 | ROS/API call | `self.declare_parameter("debug_image_topic", "/perception/debug_image")` |
| 40 | ROS/API call | `self.declare_parameter("confidence_threshold", 0.25)` |
| 41 | ROS/API call | `self.declare_parameter("image_size", 640)` |
| 42 | ROS/API call | `self.declare_parameter("process_every_n_frames", 5)` |
| 43 | ROS/API call | `self.declare_parameter("publish_debug_image", True)` |
| 85 | ROS/API call | `self.objects_pub = self.create_publisher(` |
| 91 | ROS/API call | `self.debug_image_pub = self.create_publisher(` |
| 97 | ROS/API call | `self.image_sub = self.create_subscription(` |
| 188 | ROS/API call | `self.objects_pub.publish(objects_msg)` |
| 199 | ROS/API call | `self.debug_image_pub.publish(debug_msg)` |
| 18 | Source symbol | `class YoloObjectDetectionNode` |
| 30 | Source symbol | `def __init__` |
| 116 | Source symbol | `def get_class_name` |
| 127 | Source symbol | `def image_callback` |
| 209 | Source symbol | `def main` |

## objects_json_saver_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/objects_json_saver_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/objects_json_saver_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 31 | ROS/API call | `self.declare_parameter("objects_topic", "/perception/objects")` |
| 32 | ROS/API call | `self.declare_parameter("output_dir", str(perception_log_dir() / "yolo_object_json"))` |
| 33 | ROS/API call | `self.declare_parameter("jsonl_filename", "yolo_objects.jsonl")` |
| 34 | ROS/API call | `self.declare_parameter("latest_filename", "latest_objects_pretty.json")` |
| 35 | ROS/API call | `self.declare_parameter("max_messages", 10)` |
| 53 | ROS/API call | `self.subscription = self.create_subscription(` |
| 16 | Source symbol | `class ObjectsJsonSaverNode` |
| 28 | Source symbol | `def __init__` |
| 66 | Source symbol | `def objects_callback` |
| 104 | Source symbol | `def main` |

## ocr_engine.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_engine.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_engine.py)

| Line | Kind | Evidence |

|---:|---|---|

| 17 | Source symbol | `class OCREngine` |
| 19 | Source symbol | `def __init__` |
| 81 | Source symbol | `def recognize` |
| 142 | Source symbol | `def recognize_file` |
| 159 | Source symbol | `def save_results` |

## ocr_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 32 | ROS/API call | `self.declare_parameter(` |
| 36 | ROS/API call | `self.declare_parameter(` |
| 40 | ROS/API call | `self.declare_parameter("ocr_width", 480)` |
| 41 | ROS/API call | `self.declare_parameter("ocr_height", 360)` |
| 42 | ROS/API call | `self.declare_parameter("min_confidence", 0.70)` |
| 43 | ROS/API call | `self.declare_parameter("max_processing_hz", 2.0)` |
| 44 | ROS/API call | `self.declare_parameter("skip_duplicates", True)` |
| 45 | ROS/API call | `self.declare_parameter("publish_annotated_image", True)` |
| 46 | ROS/API call | `self.declare_parameter("annotated_image_topic", "/ocr/image")` |
| 47 | ROS/API call | `self.declare_parameter("font_path", "")` |
| 48 | ROS/API call | `self.declare_parameter("font_size", 18)` |
| 157 | ROS/API call | `self.subscription = self.create_subscription(` |
| 166 | ROS/API call | `self.result_publisher = self.create_publisher(` |
| 176 | ROS/API call | `self.annotated_publisher = self.create_publisher(` |
| 461 | ROS/API call | `self.result_publisher.publish(output)` |
| 481 | ROS/API call | `self.annotated_publisher.publish(` |
| 24 | Source symbol | `class OCRNode` |
| 26 | Source symbol | `def __init__` |
| 216 | Source symbol | `def image_callback` |
| 234 | Source symbol | `def processing_loop` |
| 323 | Source symbol | `def process_frame` |
| 512 | Source symbol | `def stop` |
| 551 | Source symbol | `def main` |

## ocr_visualizer.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_visualizer.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_visualizer.py)

| Line | Kind | Evidence |

|---:|---|---|

| 10 | Source symbol | `class OCRVisualizer` |
| 12 | Source symbol | `def __init__` |
| 61 | Source symbol | `def annotate` |

## opencv_perception_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/opencv_perception_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/opencv_perception_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 25 | ROS/API call | `self.subscription = self.create_subscription(` |
| 32 | ROS/API call | `self.gray_publisher = self.create_publisher(` |
| 38 | ROS/API call | `self.edge_publisher = self.create_publisher(` |
| 117 | ROS/API call | `self.gray_publisher.publish(gray_msg)` |
| 118 | ROS/API call | `self.edge_publisher.publish(edge_msg)` |
| 13 | Source symbol | `class OpenCVPerceptionNode` |
| 15 | Source symbol | `def __init__` |
| 60 | Source symbol | `def image_callback` |
| 145 | Source symbol | `def main` |

## paths.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py)

| Line | Kind | Evidence |

|---:|---|---|

| 7 | Source symbol | `def package_share` |
| 13 | Source symbol | `def perception_log_dir` |
| 22 | Source symbol | `def simulation_root` |
| 35 | Source symbol | `def fixture_image` |
| 39 | Source symbol | `def yolo_model` |

## perception_fusion_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/perception_fusion_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/perception_fusion_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 71 | ROS/API call | `self.declare_parameter(` |
| 76 | ROS/API call | `self.declare_parameter(` |
| 81 | ROS/API call | `self.declare_parameter(` |
| 86 | ROS/API call | `self.declare_parameter(` |
| 91 | ROS/API call | `self.declare_parameter(` |
| 96 | ROS/API call | `self.declare_parameter(` |
| 101 | ROS/API call | `self.declare_parameter(` |
| 211 | ROS/API call | `self.create_subscription(` |
| 220 | ROS/API call | `self.create_subscription(` |
| 230 | ROS/API call | `self.create_subscription(` |
| 285 | ROS/API call | `self.create_publisher(` |
| 293 | ROS/API call | `self.create_publisher(` |
| 366 | ROS/API call | `self.create_subscription(` |
| 1195 | ROS/API call | `self._image_publisher.publish(` |
| 1319 | ROS/API call | `self._result_publisher.publish(` |
| 58 | Source symbol | `class PerceptionFusionNode` |
| 60 | Source symbol | `def __init__` |
| 334 | Source symbol | `def _create_json_subscription` |
| 341 | Source symbol | `def callback` |
| 378 | Source symbol | `def _on_segmentation_mask` |
| 419 | Source symbol | `def _on_objects` |
| 500 | Source symbol | `def _object_label` |
| 527 | Source symbol | `def _active_functions` |
| 561 | Source symbol | `def _build_overall_result` |
| 950 | Source symbol | `def _on_image` |
| 1336 | Source symbol | `def main` |

## perception_runtime_manager_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/perception_runtime_manager_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/perception_runtime_manager_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 76 | ROS/API call | `self.create_service(` |
| 84 | ROS/API call | `self.create_service(` |
| 92 | ROS/API call | `self.create_service(` |
| 19 | Source symbol | `class PerceptionRuntimeManager` |
| 39 | Source symbol | `def __init__` |
| 113 | Source symbol | `def node_running` |
| 131 | Source symbol | `def wait_for_node` |
| 177 | Source symbol | `def get_active_functions` |
| 234 | Source symbol | `def set_active_functions` |
| 281 | Source symbol | `def fusion_enable` |
| 311 | Source symbol | `def fusion_disable` |
| 345 | Source symbol | `def segmentation_command` |
| 392 | Source symbol | `def owned_process_running` |
| 407 | Source symbol | `def start_owned_segmentation` |
| 518 | Source symbol | `def stop_owned_segmentation` |
| 656 | Source symbol | `def start_segmentation` |
| 710 | Source symbol | `def stop_segmentation` |
| 767 | Source symbol | `def status_segmentation` |
| 827 | Source symbol | `def shutdown_owned_children` |
| 844 | Source symbol | `def main` |

## save_segmentation_image_once.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/save_segmentation_image_once.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/save_segmentation_image_once.py)

| Line | Kind | Evidence |

|---:|---|---|

| 17 | ROS/API call | `self.declare_parameter(` |
| 22 | ROS/API call | `self.declare_parameter(` |
| 27 | ROS/API call | `self.declare_parameter(` |
| 47 | ROS/API call | `self.sub = self.create_subscription(` |
| 13 | Source symbol | `class SaveSegmentationImageOnce` |
| 14 | Source symbol | `def __init__` |
| 66 | Source symbol | `def image_callback` |
| 105 | Source symbol | `def main` |

## yolo_engine.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_engine.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_engine.py)

| Line | Kind | Evidence |

|---:|---|---|

| 16 | Source symbol | `class YOLOEngine` |
| 18 | Source symbol | `def __init__` |
| 124 | Source symbol | `def detect` |
| 317 | Source symbol | `def detect_file` |
| 334 | Source symbol | `def annotate` |

## yolo_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 61 | ROS/API call | `self.declare_parameter(name, value)` |
| 172 | ROS/API call | `self.result_publisher = self.create_publisher(` |
| 183 | ROS/API call | `self.create_publisher(` |
| 191 | ROS/API call | `self.create_subscription(` |
| 474 | ROS/API call | `"""Convert, detect and publish a single frame."""` |
| 618 | ROS/API call | `self.result_publisher.publish(output)` |
| 651 | ROS/API call | `self.annotated_publisher.publish(` |
| 30 | Source symbol | `class YOLONode` |
| 33 | Source symbol | `def __init__` |
| 224 | Source symbol | `def parameter` |
| 228 | Source symbol | `def validate_parameters` |
| 330 | Source symbol | `def image_callback` |
| 348 | Source symbol | `def worker_main` |
| 473 | Source symbol | `def process_frame` |
| 667 | Source symbol | `def statistics` |
| 698 | Source symbol | `def log_statistics` |
| 732 | Source symbol | `def stop` |
| 765 | Source symbol | `def main` |

## yolo_segmentation_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_segmentation_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_segmentation_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 27 | ROS/API call | `self.declare_parameter(` |
| 32 | ROS/API call | `self.declare_parameter(` |
| 37 | ROS/API call | `self.declare_parameter("confidence_threshold", 0.40)` |
| 38 | ROS/API call | `self.declare_parameter("mask_threshold", 0.50)` |
| 39 | ROS/API call | `self.declare_parameter("image_size", 640)` |
| 40 | ROS/API call | `self.declare_parameter("device", "cpu")` |
| 41 | ROS/API call | `self.declare_parameter("max_fps", 2.0)` |
| 79 | ROS/API call | `self.image_sub = self.create_subscription(` |
| 89 | ROS/API call | `self.mask_pub = self.create_publisher(` |
| 95 | ROS/API call | `self.declare_parameter(` |
| 111 | ROS/API call | `self.debug_pub = self.create_publisher(` |
| 117 | ROS/API call | `self.result_pub = self.create_publisher(` |
| 369 | ROS/API call | `self.mask_pub.publish(mask_msg)` |
| 380 | ROS/API call | `self.debug_pub.publish(debug_msg)` |
| 394 | ROS/API call | `self.result_pub.publish(json_msg)` |
| 20 | Source symbol | `class YoloSegmentationNode` |
| 21 | Source symbol | `def __init__` |
| 150 | Source symbol | `def image_callback` |
| 353 | Source symbol | `def publish_outputs` |
| 396 | Source symbol | `def main` |

## test_copyright.py

[Booster_T2/ros2_ws/src/booster_t2_perception/test/test_copyright.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/test/test_copyright.py)

| Line | Kind | Evidence |

|---:|---|---|

| 23 | Source symbol | `def test_copyright` |

## test_flake8.py

[Booster_T2/ros2_ws/src/booster_t2_perception/test/test_flake8.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/test/test_flake8.py)

| Line | Kind | Evidence |

|---:|---|---|

| 21 | Source symbol | `def test_flake8` |

## test_pep257.py

[Booster_T2/ros2_ws/src/booster_t2_perception/test/test_pep257.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/test/test_pep257.py)

| Line | Kind | Evidence |

|---:|---|---|

| 21 | Source symbol | `def test_pep257` |

## image_debug_node.py

[Booster_T2/ros2_ws/src/booster_t2_perception/tools/image_debug_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/tools/image_debug_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 35 | ROS/API call | `self.declare_parameter("input_topic", "/camera/color/image_raw")` |
| 36 | ROS/API call | `self.declare_parameter("debug_image_topic", "/perception/debug_image")` |
| 58 | ROS/API call | `self.image_sub = self.create_subscription(` |
| 68 | ROS/API call | `self.debug_pub = self.create_publisher(` |
| 205 | ROS/API call | `self.debug_pub.publish(debug_msg)` |
| 12 | Source symbol | `class ImageDebugNode` |
| 29 | Source symbol | `def __init__` |
| 88 | Source symbol | `def image_callback` |
| 208 | Source symbol | `def main` |

## action_browser.py

[Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/action_browser.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/action_browser.py)

| Line | Kind | Evidence |

|---:|---|---|

| 18 | Source symbol | `class ActionBrowser` |
| 21 | Source symbol | `def __init__` |
| 98 | Source symbol | `def refresh_actions` |
| 105 | Source symbol | `def select_action` |
| 124 | Source symbol | `def load_motion` |
| 128 | Source symbol | `def accept_motion` |
| 143 | Source symbol | `def toggle_pause` |
| 156 | Source symbol | `def restart` |
| 164 | Source symbol | `def begin_orbit` |
| 168 | Source symbol | `def orbit` |
| 175 | Source symbol | `def zoom` |
| 179 | Source symbol | `def tick` |
| 213 | Source symbol | `def close` |
| 219 | Source symbol | `def run_action_browser` |

## batch.py

[Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/batch.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/batch.py)

| Line | Kind | Evidence |

|---:|---|---|

| 27 | Source symbol | `def digest` |
| 32 | Source symbol | `def atomic_output` |
| 43 | Source symbol | `def write_manifest` |
| 48 | Source symbol | `def select_model` |
| 58 | Source symbol | `def load_preview` |
| 88 | Source symbol | `def validated_arrays` |
| 126 | Source symbol | `def run` |
| 140 | Source symbol | `def process` |
| 209 | Source symbol | `def main` |

## bvh.py

[Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh.py)

| Line | Kind | Evidence |

|---:|---|---|

| 12 | Source symbol | `class Joint` |
| 23 | Source symbol | `class BvhClip` |
| 30 | Source symbol | `def forward_kinematics` |
| 65 | Source symbol | `def read_bvh` |
| 79 | Source symbol | `def take` |
| 85 | Source symbol | `def expect` |
| 90 | Source symbol | `def offset` |
| 97 | Source symbol | `def parse_joint` |

## bvh_retarget_node.py

[Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh_retarget_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 29 | ROS/API call | `bvh = self.declare_parameter('bvh_path', '').value` |
| 30 | ROS/API call | `dataset = self.declare_parameter('dataset_dir', '').value` |
| 31 | ROS/API call | `library = self.declare_parameter('library_path', '').value` |
| 32 | ROS/API call | `model = self.declare_parameter('model_path', '').value` |
| 33 | ROS/API call | `self.mode = self.declare_parameter('mode', 'upper').value` |
| 34 | ROS/API call | `speed = self.declare_parameter('speed', 1.0).value` |
| 35 | ROS/API call | `self.loop = self.declare_parameter('loop', False).value` |
| 36 | ROS/API call | `self.show_viewer = self.declare_parameter('viewer', False).value` |
| 59 | ROS/API call | `self.publisher = self.create_publisher(JointState, '/booster_t2/retarget/joint_states', 10)` |
| 110 | ROS/API call | `timer = self.create_timer(1.0 / 60.0, lambda: self.advance(viewer))` |
| 118 | ROS/API call | `"""Advance the MuJoCo pose and publish the corresponding preview state."""` |
| 146 | ROS/API call | `self.publisher.publish(message)` |
| 24 | Source symbol | `class BvhRetargetNode` |
| 27 | Source symbol | `def configure` |
| 68 | Source symbol | `def reset_pose` |
| 76 | Source symbol | `def set_motion` |
| 88 | Source symbol | `def apply_pose` |
| 107 | Source symbol | `def play` |
| 117 | Source symbol | `def advance` |
| 151 | Source symbol | `def main` |

## catalog.py

[Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/catalog.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/catalog.py)

| Line | Kind | Evidence |

|---:|---|---|

| 20 | Source symbol | `class Action` |
| 27 | Source symbol | `def read_catalog` |

## live_pose.py

[Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/live_pose.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/live_pose.py)

| Line | Kind | Evidence |

|---:|---|---|

| 13 | Source symbol | `class Limb` |
| 20 | Source symbol | `class LivePose` |
| 23 | Source symbol | `def __init__` |
| 38 | Source symbol | `def limb` |
| 48 | Source symbol | `def ground` |
| 55 | Source symbol | `def update` |
| 83 | Source symbol | `def fit` |
| 107 | Source symbol | `def foot_axes` |

## live_pose_viewer.py

[Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/live_pose_viewer.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/live_pose_viewer.py)

| Line | Kind | Evidence |

|---:|---|---|

| 31 | ROS/API call | `model = self.declare_parameter('model_path', '').value` |
| 32 | ROS/API call | `overlay = self.declare_parameter(` |
| 35 | ROS/API call | `results = self.declare_parameter('results_topic', '/humanoid/perception/human_pose').value` |
| 41 | ROS/API call | `self.create_subscription(Image, overlay, self.on_image, image_qos)` |
| 42 | ROS/API call | `self.create_subscription(String, results, self.on_result, 10)` |
| 26 | Source symbol | `class PoseViewerNode` |
| 29 | Source symbol | `def configure` |
| 44 | Source symbol | `def on_image` |
| 50 | Source symbol | `def on_result` |
| 65 | Source symbol | `def pair` |
| 77 | Source symbol | `class PoseWindow` |
| 80 | Source symbol | `def __init__` |
| 105 | Source symbol | `def pane` |
| 115 | Source symbol | `def draw` |
| 122 | Source symbol | `def render_robot` |
| 128 | Source symbol | `def display` |
| 144 | Source symbol | `def tick` |
| 167 | Source symbol | `def run_window` |
| 177 | Source symbol | `def receive` |
| 205 | Source symbol | `def main` |

## lower_body.py

[Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/lower_body.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/lower_body.py)

| Line | Kind | Evidence |

|---:|---|---|

| 17 | Source symbol | `class LowerBodyMotion` |
| 30 | Source symbol | `def fit_leg` |
| 44 | Source symbol | `def residual` |
| 67 | Source symbol | `def lowest_sole` |
| 75 | Source symbol | `def retarget_lower_body` |

## upper_body.py

[Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/upper_body.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/upper_body.py)

| Line | Kind | Evidence |

|---:|---|---|

| 21 | Source symbol | `class UpperBodyMotion` |
| 30 | Source symbol | `def source_joint` |
| 42 | Source symbol | `def unit` |
| 50 | Source symbol | `def fit_arm` |
| 64 | Source symbol | `def residual` |
| 82 | Source symbol | `def retarget_upper_body` |

## whole_body.py

[Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/whole_body.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/whole_body.py)

| Line | Kind | Evidence |

|---:|---|---|

| 9 | Source symbol | `def retarget_whole_body` |

## test_batch_preview.py

[Booster_T2/ros2_ws/src/booster_t2_retarget/test/test_batch_preview.py](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/test/test_batch_preview.py)

| Line | Kind | Evidence |

|---:|---|---|

| 13 | Source symbol | `def fixture` |
| 14 | Source symbol | `def joint` |
| 36 | Source symbol | `class BatchPreviewTest` |
| 37 | Source symbol | `def test_exports_reloads_and_resumes_each_mode` |

## booster_sdk_locomotion_backend.hpp

[Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/booster_sdk_locomotion_backend.hpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/booster_sdk_locomotion_backend.hpp)

| Line | Kind | Evidence |

|---:|---|---|

| 11 | Source symbol | `class BoosterSdkLocomotionBackend final` |
| 16 | Source symbol | `bool Initialize(` |
| 22 | Source symbol | `bool Ready() const;` |
| 24 | Source symbol | `bool EnsureWalkingMode(` |
| 28 | Source symbol | `bool MoveCommand(` |
| 35 | Source symbol | `bool StopCommand(` |

## ros_teleop_core.hpp

[Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_core.hpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_core.hpp)

| Line | Kind | Evidence |

|---:|---|---|

| 46 | Source symbol | `class RosTeleopCore` |
| 69 | Source symbol | `void SetDeadman(` |
| 74 | Source symbol | `void SetExecuteRequested(` |
| 90 | Source symbol | `bool Deadman() const;` |
| 93 | Source symbol | `bool ExecuteRequested() const;` |
| 99 | Source symbol | `static bool IsFinite(` |
| 104 | Source symbol | `static bool IsWithinLimits(` |

## ros_teleop_formatter.hpp

[Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_formatter.hpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_formatter.hpp)

| Line | Kind | Evidence |

|---:|---|---|

| 12 | Source symbol | `class RosTeleopFormatter` |

## booster_t2_actions_node.cpp

[Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_actions_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_actions_node.cpp)

| Line | Kind | Evidence |

|---:|---|---|

| 21 | ROS/API call | `const auto iface = declare_parameter<std::string>("sdk_network_interface", "eth0");` |
| 22 | ROS/API call | `const auto domain = declare_parameter<int>("sdk_domain_id", 0);` |
| 25 | ROS/API call | `service_ = create_service<booster_interface::srv::RpcService>(` |
| 61 | ROS/API call | `const auto topic = declare_parameter<std::string>("battery_topic", "/booster_t2/battery_state");` |
| 62 | ROS/API call | `battery_pub_ = create_publisher<sensor_msgs::msg::BatteryState>(topic, 10);` |
| 72 | ROS/API call | `battery_pub_->publish(msg);` |
| 18 | Source symbol | `class ActionsNode : public rclcpp::Node {` |
| 60 | Source symbol | `void start_battery_relay() {` |
| 87 | Source symbol | `int main(int argc, char** argv) {` |

## booster_t2_bridge_node.cpp

[Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_bridge_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_bridge_node.cpp)

| Line | Kind | Evidence |

|---:|---|---|

| 32 | ROS/API call | `declare_parameter<int>(` |
| 101 | ROS/API call | `create_publisher<` |
| 108 | ROS/API call | `create_publisher<` |
| 115 | ROS/API call | `create_service<` |
| 164 | ROS/API call | `status_publisher_->publish(` |
| 178 | ROS/API call | `capabilities_publisher_->publish(` |
| 22 | Source symbol | `class BoosterT2BridgeNode final` |
| 154 | Source symbol | `void PublishStatus()` |
| 183 | Source symbol | `void HandleGetStatus(` |
| 234 | Source symbol | `int main(` |

## booster_t2_teleop_node.cpp

[Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp)

| Line | Kind | Evidence |

|---:|---|---|

| 38 | ROS/API call | `declare_parameter<int>(` |
| 43 | ROS/API call | `declare_parameter<bool>(` |
| 49 | ROS/API call | `declare_parameter<bool>(` |
| 56 | ROS/API call | `declare_parameter<int>(` |
| 62 | ROS/API call | `declare_parameter<std::string>(` |
| 209 | ROS/API call | `create_subscription<` |
| 221 | ROS/API call | `create_subscription<` |
| 233 | ROS/API call | `create_subscription<` |
| 245 | ROS/API call | `create_publisher<` |
| 539 | ROS/API call | `* Evaluate the stale-command watchdog and always publish` |
| 584 | ROS/API call | `status_publisher_->publish(` |
| 27 | Source symbol | `class BoosterT2TeleopNode final` |
| 302 | Source symbol | `void RequestPhysicalStop(` |
| 373 | Source symbol | `void HandleCmdVel(` |
| 486 | Source symbol | `void HandleDeadman(` |
| 511 | Source symbol | `void HandleExecuteRequest(` |
| 536 | Source symbol | `void HandleWatchdog()` |
| 571 | Source symbol | `void PublishDecision(` |
| 641 | Source symbol | `int main(` |

## test_action_payloads.cpp

[Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_action_payloads.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_action_payloads.cpp)

| Line | Kind | Evidence |

|---:|---|---|

| 3 | Source symbol | `int main() {` |

## test_battery_relay.cpp

[Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_battery_relay.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_battery_relay.cpp)

| Line | Kind | Evidence |

|---:|---|---|

| 4 | Source symbol | `int main() {` |

## test_bridge_contract.py

[Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_bridge_contract.py](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_bridge_contract.py)

| Line | Kind | Evidence |

|---:|---|---|

| 35 | ROS/API call | `'create_publisher',` |
| 36 | ROS/API call | `'create_service',` |
| 91 | ROS/API call | `if "create_subscription" in text:` |

## test_ros_teleop_core.cpp

[Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_ros_teleop_core.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_ros_teleop_core.cpp)

| Line | Kind | Evidence |

|---:|---|---|

| 18 | Source symbol | `bool Expect(` |
| 47 | Source symbol | `int main()` |

## capture.py

[Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py)

| Line | Kind | Evidence |

|---:|---|---|

| 23 | ROS/API call | `self.mode = self.declare_parameter("mode", "SIM").value` |
| 26 | ROS/API call | `self.directory = Path(self.declare_parameter("motion_directory", "~/.ros/booster_motions").value).expanduser()` |
| 27 | ROS/API call | `self.declare_parameter("preview_file", "")` |
| 33 | ROS/API call | `self.create_subscription(JointState, self.declare_parameter("joint_topic", "/joint_states").value,` |
| 35 | ROS/API call | `self.status = self.create_publisher(String, "/sim2real/motion_status", 10)` |
| 36 | ROS/API call | `self.view = self.create_publisher(JointState, "/sim2real/preview/joint_states", 10)` |
| 39 | ROS/API call | `self.create_service(Trigger, f"/sim2real/{name}", handler)` |
| 41 | ROS/API call | `self.create_timer(.02, self.tick, clock=self.steady)` |
| 53 | ROS/API call | `self.status.publish(String(data="Recording cancelled after joint layout change or sample limit"))` |
| 109 | ROS/API call | `self.status.publish(String(data="Preview cancelled: physical joint feedback is stale or changed"))` |
| 118 | ROS/API call | `self.view.publish(msg)` |
| 122 | ROS/API call | `self.status.publish(String(data=f"SHADOW maximum joint difference: {error:.3f} rad"))` |
| 20 | Source symbol | `class Capture` |
| 21 | Source symbol | `def __init__` |
| 43 | Source symbol | `def observe` |
| 59 | Source symbol | `def start` |
| 72 | Source symbol | `def finish` |
| 85 | Source symbol | `def load` |
| 104 | Source symbol | `def tick` |
| 125 | Source symbol | `def cancel` |
| 133 | Source symbol | `def main` |

## motion_file.py

[Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/motion_file.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/motion_file.py)

| Line | Kind | Evidence |

|---:|---|---|

| 10 | Source symbol | `def validate` |
| 36 | Source symbol | `def save` |

## stationary_scan.py

[Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py)

| Line | Kind | Evidence |

|---:|---|---|

| 19 | ROS/API call | `self.angles = self.declare_parameter("viewpoints_rad", [-.45, 0., .45, 0.]).value` |
| 26 | ROS/API call | `self.yaw_pub = self.create_publisher(Float64, "/slam_validation/head/aa_head_yaw_joint", 1)` |
| 27 | ROS/API call | `self.status = self.create_publisher(String, "/auto_scan/status", 10)` |
| 28 | ROS/API call | `self.create_subscription(JointState, "/joint_states", self.joints, qos_profile_sensor_data)` |
| 30 | ROS/API call | `self.create_subscription(kind, f"/boostercamera/head/{suffix}",` |
| 32 | ROS/API call | `self.create_service(Trigger, "/auto_scan/start", self.start)` |
| 33 | ROS/API call | `self.create_service(Trigger, "/auto_scan/cancel", self.cancel)` |
| 35 | ROS/API call | `self.create_timer(.1, self.tick, clock=self.steady)` |
| 65 | ROS/API call | `self.yaw_pub.publish(Float64(data=self.angles[self.index]))` |
| 66 | ROS/API call | `self.status.publish(String(data=f"SCANNING {self.index + 1}/{len(self.angles)}"))` |
| 70 | ROS/API call | `self.yaw_pub.publish(Float64(data=0.))` |
| 71 | ROS/API call | `self.status.publish(String(data=status))` |
| 16 | Source symbol | `class Scan` |
| 17 | Source symbol | `def __init__` |
| 37 | Source symbol | `def camera` |
| 40 | Source symbol | `def joints` |
| 46 | Source symbol | `def sensors_ready` |
| 52 | Source symbol | `def start` |
| 62 | Source symbol | `def begin` |
| 68 | Source symbol | `def end` |
| 73 | Source symbol | `def cancel` |
| 80 | Source symbol | `def tick` |
| 99 | Source symbol | `def main` |

## autonomy_permit.py

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/autonomy_permit.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/autonomy_permit.py)

| Line | Kind | Evidence |

|---:|---|---|

| 14 | ROS/API call | `publishers = [node.create_publisher(Bool, topic, 1) for topic in topics]` |
| 21 | ROS/API call | `def publish(value):` |
| 23 | ROS/API call | `publisher.publish(Bool(data=value))` |
| 28 | ROS/API call | `publish(False)` |
| 33 | ROS/API call | `publish(True)` |
| 40 | ROS/API call | `publish(True)` |
| 9 | Source symbol | `def main` |
| 21 | Source symbol | `def publish` |
| 25 | Source symbol | `def stop` |
| 30 | Source symbol | `def press` |
| 35 | Source symbol | `def tick` |

## benchmark_slam.py

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/benchmark_slam.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/benchmark_slam.py)

| Line | Kind | Evidence |

|---:|---|---|

| 145 | ROS/API call | `node.create_subscription(Clock, "/clock", clock_update, qos_profile_sensor_data)` |
| 146 | ROS/API call | `node.create_subscription(TFMessage, "/booster_rgbd/ground_truth", truth_update, qos_profile_sensor_data)` |
| 147 | ROS/API call | `node.create_subscription(JointState, "/joint_states", joint_update, qos_profile_sensor_data)` |
| 148 | ROS/API call | `node.create_subscription(Info, "/rtabmap/info", lambda msg: updates.append(` |
| 22 | Source symbol | `def angle` |
| 27 | Source symbol | `def wrap` |
| 31 | Source symbol | `def coordinates` |
| 36 | Source symbol | `def errors` |
| 51 | Source symbol | `def relative_start` |
| 65 | Source symbol | `def relative_increments` |
| 80 | Source symbol | `def main` |
| 88 | Source symbol | `def gz_publish` |
| 98 | Source symbol | `def clock_update` |
| 104 | Source symbol | `def truth_update` |
| 110 | Source symbol | `def joint_update` |
| 113 | Source symbol | `def read_estimate` |
| 123 | Source symbol | `def step` |
| 138 | Source symbol | `def velocity` |

## cart_keyboard.py

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/cart_keyboard.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/cart_keyboard.py)

| Line | Kind | Evidence |

|---:|---|---|

| 71 | ROS/API call | `self.publish()` |
| 74 | ROS/API call | `def publish(self):` |
| 77 | ROS/API call | `self.publisher.publish(message)` |
| 81 | ROS/API call | `self.publish()` |
| 101 | ROS/API call | `controls = CartKeyboard(window, node.create_publisher(Twist, VELOCITY_TOPIC, 10))` |
| 20 | Source symbol | `class CartKeyboard` |
| 21 | Source symbol | `def __init__` |
| 41 | Source symbol | `def press` |
| 52 | Source symbol | `def release` |
| 58 | Source symbol | `def finish_release` |
| 63 | Source symbol | `def update_command` |
| 74 | Source symbol | `def publish` |
| 79 | Source symbol | `def refresh` |
| 84 | Source symbol | `def stop` |
| 91 | Source symbol | `def close` |
| 96 | Source symbol | `def main` |

## corridor_apriltags.py

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/corridor_apriltags.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/corridor_apriltags.py)

| Line | Kind | Evidence |

|---:|---|---|

| 16 | ROS/API call | `"""Detect AprilTag IDs and publish their pixel corners with the image stamp."""` |
| 32 | ROS/API call | `self.tags = self.create_publisher(String, "/booster_corridor/apriltags", 10)` |
| 33 | ROS/API call | `self.create_subscription(` |
| 47 | ROS/API call | `self.tags.publish(String(data=json.dumps({` |
| 15 | Source symbol | `class CorridorAprilTags` |
| 18 | Source symbol | `def __init__` |
| 37 | Source symbol | `def on_image` |
| 58 | Source symbol | `def main` |

## frontier_route.py

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py)

| Line | Kind | Evidence |

|---:|---|---|

| 10 | Source symbol | `class FrontierGrid` |
| 11 | Source symbol | `def __init__` |
| 22 | Source symbol | `def cell` |
| 25 | Source symbol | `def point` |
| 28 | Source symbol | `def clear` |
| 32 | Source symbol | `def segment_clear` |
| 37 | Source symbol | `def route` |

## gazebo_camera_route.py

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_camera_route.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_camera_route.py)

| Line | Kind | Evidence |

|---:|---|---|

| 60 | ROS/API call | `self.six_dof = self.declare_parameter("six_dof", False).value` |
| 61 | ROS/API call | `self.client = self.create_client(SetEntityPose, "/world/booster_rgbd/set_pose")` |
| 62 | ROS/API call | `self.finished = self.create_publisher(` |
| 66 | ROS/API call | `self.finished.publish(Bool(data=False))` |
| 69 | ROS/API call | `self.timer = self.create_timer(0.05, self.step)` |
| 95 | ROS/API call | `self.finished.publish(Bool(data=True))` |
| 20 | Source symbol | `def camera_pose` |
| 34 | Source symbol | `def camera_orientation` |
| 47 | Source symbol | `def camera_pose_request` |
| 57 | Source symbol | `class GazeboCameraRoute` |
| 58 | Source symbol | `def __init__` |
| 71 | Source symbol | `def step` |
| 90 | Source symbol | `def pose_set` |
| 104 | Source symbol | `def main` |

## gazebo_corridor_mission.py

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_mission.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_mission.py)

| Line | Kind | Evidence |

|---:|---|---|

| 32 | ROS/API call | `self.auto_navigate = self.declare_parameter("auto_navigate", True).value` |
| 33 | ROS/API call | `coordinates = self.declare_parameter(` |
| 36 | ROS/API call | `stations = self.declare_parameter("inspection_indices", Parameter.Type.INTEGER_ARRAY).value` |
| 37 | ROS/API call | `names = self.declare_parameter("inspection_names", Parameter.Type.STRING_ARRAY).value` |
| 38 | ROS/API call | `self.goal_index = self.declare_parameter("navigation_goal_index", -1).value` |
| 55 | ROS/API call | `self.finished = self.create_publisher(` |
| 59 | ROS/API call | `self.finished.publish(Bool(data=False))` |
| 60 | ROS/API call | `self.commands = self.create_publisher(Twist, "/booster_corridor/cmd_vel", 10)` |
| 61 | ROS/API call | `self.goals = self.create_publisher(PoseStamped, "/goal_pose", 10)` |
| 62 | ROS/API call | `self.create_subscription(TFMessage, "/booster_rgbd/ground_truth", self.on_truth, 10)` |
| 63 | ROS/API call | `self.create_subscription(OccupancyGrid, "/global_costmap/costmap", self.on_grid, 10)` |
| 64 | ROS/API call | `self.timer = self.create_timer(0.1, self.step)` |
| 97 | ROS/API call | `self.commands.publish(Twist())` |
| 101 | ROS/API call | `self.commands.publish(Twist())` |
| 129 | ROS/API call | `self.commands.publish(command)` |
| 138 | ROS/API call | `self.commands.publish(command)` |
| 140 | ROS/API call | `self.finished.publish(Bool(data=True))` |
| 144 | ROS/API call | `self.commands.publish(command)` |
| 165 | ROS/API call | `self.goals.publish(self.goal)` |
| 27 | Source symbol | `class CorridorMission` |
| 30 | Source symbol | `def __init__` |
| 66 | Source symbol | `def on_truth` |
| 73 | Source symbol | `def on_grid` |
| 77 | Source symbol | `def age` |
| 82 | Source symbol | `def map_pose` |
| 90 | Source symbol | `def step` |
| 146 | Source symbol | `def send_demo_goal` |
| 173 | Source symbol | `def main` |

## gazebo_corridor_odometry.py

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_odometry.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_odometry.py)

| Line | Kind | Evidence |

|---:|---|---|

| 23 | ROS/API call | `self.six_dof = self.declare_parameter("six_dof", False).value` |
| 28 | ROS/API call | `self.odom = self.create_publisher(Odometry, "/booster_corridor/odom", 10)` |
| 30 | ROS/API call | `self.create_subscription(Imu, "/booster_corridor/imu", self.on_imu, qos_profile_sensor_data)` |
| 31 | ROS/API call | `self.create_subscription(` |
| 97 | ROS/API call | `self.odom.publish(msg)` |
| 18 | Source symbol | `class CorridorOdometry` |
| 21 | Source symbol | `def __init__` |
| 35 | Source symbol | `def on_imu` |
| 44 | Source symbol | `def on_wheels` |
| 100 | Source symbol | `def main` |

## gazebo_path_follower.py

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_path_follower.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_path_follower.py)

| Line | Kind | Evidence |

|---:|---|---|

| 56 | ROS/API call | `self.route_ready = not self.declare_parameter("wait_for_mapping_route", True).value` |
| 57 | ROS/API call | `self.wheel_control = self.declare_parameter("wheel_control", False).value` |
| 73 | ROS/API call | `self.velocity = self.create_publisher(Twist, "/booster_corridor/cmd_vel", 10)` |
| 74 | ROS/API call | `self.replan = self.create_publisher(PoseStamped, "/goal_pose", 10)` |
| 76 | ROS/API call | `self.client = self.create_client(SetEntityPose, "/world/booster_rgbd/set_pose")` |
| 77 | ROS/API call | `self.create_subscription(` |
| 80 | ROS/API call | `self.create_subscription(Path, "/rgbd_navigation/path", self.receive_path, 10)` |
| 81 | ROS/API call | `self.create_subscription(Empty, "/rgbd_navigation/cancel", self.cancel, 10)` |
| 82 | ROS/API call | `self.create_subscription(` |
| 85 | ROS/API call | `self.create_subscription(` |
| 89 | ROS/API call | `self.create_timer(STEP_SECONDS, self.step)` |
| 141 | ROS/API call | `self.velocity.publish(Twist())` |
| 148 | ROS/API call | `self.velocity.publish(Twist())` |
| 167 | ROS/API call | `self.replan.publish(goal)` |
| 240 | ROS/API call | `self.velocity.publish(command)` |
| 33 | Source symbol | `def yaw_of` |
| 40 | Source symbol | `def clear_cell` |
| 53 | Source symbol | `class GazeboPathFollower` |
| 54 | Source symbol | `def __init__` |
| 91 | Source symbol | `def mapping_state` |
| 98 | Source symbol | `def receive_grid` |
| 101 | Source symbol | `def receive_truth` |
| 107 | Source symbol | `def receive_path` |
| 133 | Source symbol | `def cancel` |
| 137 | Source symbol | `def stop` |
| 144 | Source symbol | `def wait_for_inputs` |
| 156 | Source symbol | `def blocked_step` |
| 170 | Source symbol | `def fresh` |
| 177 | Source symbol | `def step` |
| 256 | Source symbol | `def pose_set` |
| 268 | Source symbol | `def main` |

## physical_frontier.py

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py)

| Line | Kind | Evidence |

|---:|---|---|

| 30 | ROS/API call | `self.drive = self.declare_parameter("hardware_motion", False).value` |
| 31 | ROS/API call | `self.base = self.declare_parameter("base_frame", "base_footprint").value` |
| 32 | ROS/API call | `depth = self.declare_parameter("depth_topic", "/boostercamera/head/depth").value` |
| 33 | ROS/API call | `self.clearance = self.declare_parameter("clearance_m", .45).value` |
| 52 | ROS/API call | `self.create_subscription(OccupancyGrid, "/rtabmap/map", self.map_received, retained)` |
| 53 | ROS/API call | `self.create_subscription(Image, depth, self.depth_received, qos_profile_sensor_data)` |
| 54 | ROS/API call | `self.create_subscription(Bool, f"{PREFIX}/permit", self.permit_received, 1)` |
| 55 | ROS/API call | `self.coverage = self.create_publisher(Float64, f"{PREFIX}/observed_area_m2", retained)` |
| 56 | ROS/API call | `self.create_service(Trigger, f"{PREFIX}/start", self.start_exploration)` |
| 57 | ROS/API call | `self.create_service(Trigger, f"{PREFIX}/cancel", self.cancel_exploration)` |
| 58 | ROS/API call | `self.path = self.create_publisher(Path, f"{PREFIX}/path", retained)` |
| 59 | ROS/API call | `self.status = self.create_publisher(String, f"{PREFIX}/status", retained)` |
| 60 | ROS/API call | `self.preview = self.create_publisher(Twist, f"{PREFIX}/preview_cmd_vel", 1)` |
| 61 | ROS/API call | `self.motion = self.create_publisher(Twist, SDK_VELOCITY, 1) if self.drive else None` |
| 62 | ROS/API call | `self.create_timer(.1, self.tick, clock=self.get_clock())` |
| 109 | ROS/API call | `self.coverage.publish(Float64(data=float(np.count_nonzero(cells >= 0) * resolution ** 2)))` |
| 136 | ROS/API call | `self.status.publish(String(data=text))` |
| 140 | ROS/API call | `self.preview.publish(command)` |
| 145 | ROS/API call | `self.motion.publish(command)` |
| 148 | ROS/API call | `self.motion.publish(Twist())` |
| 165 | ROS/API call | `self.path.publish(path)` |
| 27 | Source symbol | `class PhysicalFrontier` |
| 28 | Source symbol | `def __init__` |
| 64 | Source symbol | `def start_exploration` |
| 73 | Source symbol | `def cancel_exploration` |
| 83 | Source symbol | `def source_fresh` |
| 87 | Source symbol | `def permit_received` |
| 93 | Source symbol | `def map_received` |
| 111 | Source symbol | `def depth_received` |
| 134 | Source symbol | `def report` |
| 139 | Source symbol | `def send` |
| 151 | Source symbol | `def stop` |
| 156 | Source symbol | `def show_path` |
| 167 | Source symbol | `def tick` |
| 240 | Source symbol | `def main` |

## rgbd_navigation_goal.py

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py)

| Line | Kind | Evidence |

|---:|---|---|

| 1 | ROS/API call | `"""Send RViz goals to Nav2 and publish the resulting path for inspection."""` |
| 8 | ROS/API call | `from rclpy.action import ActionClient` |
| 17 | ROS/API call | `self.planner = ActionClient(self, ComputePathToPose, "/compute_path_to_pose")` |
| 18 | ROS/API call | `self.path_pub = self.create_publisher(` |
| 22 | ROS/API call | `self.goal_sub = self.create_subscription(PoseStamped, "/goal_pose", self.plan, 10)` |
| 32 | ROS/API call | `self.path_pub.publish(empty_path)` |
| 62 | ROS/API call | `self.path_pub.publish(response.result.path)` |
| 14 | Source symbol | `class RgbdNavigationGoal` |
| 15 | Source symbol | `def __init__` |
| 25 | Source symbol | `def plan` |
| 41 | Source symbol | `def goal_response` |
| 53 | Source symbol | `def show_path` |
| 68 | Source symbol | `def main` |

## rgbd_playback_node.py

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_playback_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_playback_node.py)

| Line | Kind | Evidence |

|---:|---|---|

| 35 | ROS/API call | `self.declare_parameter(` |
| 39 | ROS/API call | `self.declare_parameter(` |
| 43 | ROS/API call | `self.declare_parameter(` |
| 47 | ROS/API call | `self.declare_parameter(` |
| 51 | ROS/API call | `self.declare_parameter(` |
| 55 | ROS/API call | `self.declare_parameter(` |
| 59 | ROS/API call | `self.declare_parameter(` |
| 64 | ROS/API call | `self.declare_parameter(` |
| 69 | ROS/API call | `self.declare_parameter(` |
| 74 | ROS/API call | `self.declare_parameter("fx", 525.0)` |
| 75 | ROS/API call | `self.declare_parameter("fy", 525.0)` |
| 76 | ROS/API call | `self.declare_parameter("cx", 319.5)` |
| 77 | ROS/API call | `self.declare_parameter("cy", 239.5)` |
| 117 | ROS/API call | `self.rgb_publisher = self.create_publisher(` |
| 123 | ROS/API call | `self.depth_publisher = self.create_publisher(` |
| 129 | ROS/API call | `self.info_publisher = self.create_publisher(` |
| 154 | ROS/API call | `self.timer = self.create_timer(` |
| 273 | ROS/API call | `self.info_publisher.publish(` |
| 277 | ROS/API call | `self.rgb_publisher.publish(rgb_msg)` |
| 279 | ROS/API call | `self.depth_publisher.publish(depth_msg)` |
| 22 | Source symbol | `class RGBDPlaybackNode` |
| 24 | Source symbol | `def __init__` |
| 175 | Source symbol | `def param` |
| 178 | Source symbol | `def create_camera_info` |
| 231 | Source symbol | `def playback_callback` |
| 322 | Source symbol | `def main` |

## sim_cart_pose.py

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_cart_pose.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_cart_pose.py)

| Line | Kind | Evidence |

|---:|---|---|

| 18 | ROS/API call | `self.create_subscription(TFMessage, "/booster_rgbd/ground_truth", self.receive_pose,` |
| 14 | Source symbol | `class SimCartPose` |
| 15 | Source symbol | `def __init__` |
| 21 | Source symbol | `def receive_pose` |
| 39 | Source symbol | `def main` |

## sim_sensor_rig.py

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_sensor_rig.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_sensor_rig.py)

| Line | Kind | Evidence |

|---:|---|---|

| 11 | Source symbol | `def field` |
| 15 | Source symbol | `def plugin` |
| 20 | Source symbol | `def create_world` |

## tum_dataset.py

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/tum_dataset.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/tum_dataset.py)

| Line | Kind | Evidence |

|---:|---|---|

| 13 | Source symbol | `class Frame` |
| 19 | Source symbol | `class RGBDPair` |
| 24 | Source symbol | `def difference_seconds` |
| 30 | Source symbol | `def read_index` |
| 73 | Source symbol | `def associate_frames` |
| 140 | Source symbol | `def load_pair` |
| 188 | Source symbol | `def load_dataset` |
| 209 | Source symbol | `def main` |

## validate_slam.py

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/validate_slam.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/validate_slam.py)

| Line | Kind | Evidence |

|---:|---|---|

| 203 | ROS/API call | `node.create_subscription(cls, topic, receive(label), durable if label in ("map", "cloud_map", "mapGraph") else qos_profile_sensor_data)` |
| 204 | ROS/API call | `node.create_subscription(TFMessage, "/tf", tf_receiver("/tf"), QoSProfile(depth=100))` |
| 205 | ROS/API call | `node.create_subscription(TFMessage, "/tf_static", tf_receiver("/tf_static"), durable)` |
| 35 | Source symbol | `def stamp` |
| 39 | Source symbol | `def image_depth` |
| 53 | Source symbol | `class Checks` |
| 54 | Source symbol | `def __init__` |
| 57 | Source symbol | `def report` |
| 61 | Source symbol | `def verify` |
| 65 | Source symbol | `def environment` |
| 90 | Source symbol | `def inspect_samples` |
| 143 | Source symbol | `def main` |
| 180 | Source symbol | `def receive` |
| 181 | Source symbol | `def callback` |
| 190 | Source symbol | `def tf_receiver` |
| 191 | Source symbol | `def callback` |
