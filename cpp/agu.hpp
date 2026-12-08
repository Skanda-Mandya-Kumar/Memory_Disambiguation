#pragma once
#include <cstdint>
#include <stdexcept>
inline std::uint64_t effective_address(std::uint64_t base,int imm,unsigned xlen=32){if(imm< -2048||imm>2047||(xlen!=32&&xlen!=64))throw std::invalid_argument("AGU");auto a=base+std::uint64_t(imm);return xlen==32?a&0xffffffffull:a;}
