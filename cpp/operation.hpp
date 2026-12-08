#pragma once
#include <cstdint>
struct Op{unsigned pc;char kind;std::uint64_t address;unsigned size=4;std::uint64_t value=0;unsigned address_delay=0,data_delay=0;};
