#!/usr/bin/env python

import sys
import os
import struct
import traceback
import hashlib
import hmac
import re
import string
import shutil
import fnmatch

_a = 0x61000001
_b = 0x61000002
_c = 0x4942524F
_d = 0x3C13F4BF
_e = 0xC
_f = 0x8
_g = 0x20
_h = 0x8
_i = 0x38
_j = 0x2
_k = 0x38
_l = 0x0
_m = 0x4
_n = 0x8
_o = 0x8
_p = b'\x7FELF'
_q = b'\x4F\x15\x3D\x1D'
_r = b'\x54\x14\xF5\xEE'
_s = [".bin", ".elf", ".self", ".prx", ".sprx"]
_t = {
    "1.00": 0x01000050,
    "2.00": 0x02000009,
    "3.00": 0x03000027,
    "4.00": 0x04000031,
    "5.00": 0x05000033,
    "6.00": 0x06000038,
    "7.00": 0x07000038,
    "8.00": 0x08000041,
    "9.00": 0x09000040
}

def _u(_a1, _a2, _a3):
    _a1.seek(_i)
    _a4 = _a1.read(_j)
    _a5 = struct.unpack('<H', _a4)[0]
    _a1.seek(_g)
    _a6 = _a1.read(_h)
    _a7 = struct.unpack('<Q', _a6)[0]
    for _a8 in range(_a5):
        _a1.seek(_a7 + _a8 * _k)
        _a1.seek(_a7 + _a8 * _k + _l)
        _a9 = _a1.read(_m)
        _aa = struct.unpack('<I', _a9)[0]
        _a1.seek(_a7 + _a8 * _k + _n)
        _ab = _a1.read(_o)
        _ac = struct.unpack('<Q', _ab)[0]
        _a1.seek(_ac)
        _ad = _a1.read(4)
        _ae = struct.unpack('<I', _ad)[0]
        if _aa == _a:
            if _ae != _c:
                _ac += 0x8
                _a1.seek(_ac)
                _ad = _a1.read(4)
                _ae = struct.unpack('<I', _ad)[0]
                if _ae != _c:
                    raise Exception("Invalid magic")
        elif _aa == _b:
            if _ae != _d:
                _ac += 0x8
                _a1.seek(_ac)
                _ad = _a1.read(4)
                _ae = struct.unpack('<I', _ad)[0]
                if _ae != _d:
                    print(f"[?] Invalid module param magic for file '{_a1.name}', skipping")
                    continue
        else:
            continue
        _a1.seek(_ac + _e)
        _af = struct.unpack('<I', _a1.read(4))[0]
        _a1.seek(_ac + _e)
        _a1.write(struct.pack('<I', _a2))
        print(f"Patched PS5 SDK version from 0x{_af:08X} to 0x{_a2:08X} for file '{_a1.name}'")
        _a1.seek(_ac + _f)
        _ag = struct.unpack('<I', _a1.read(4))[0]
        _a1.seek(_ac + _f)
        _a1.write(struct.pack('<I', _a3))
        print(f"Patched PS4 SDK version from 0x{_ag:08X} to 0x{_a3:08X} for file '{_a1.name}'")
        return True
    return False

def _v(_b1, _b2, _b3, _b4):
    with open(_b1, 'r+b') as _b5:
        _b5.seek(0)
        _b6 = _b5.read(4)
        if _b6 != _p:
            if _b6 == _q or _b6 == _r:
                print(f"Aborting, file '{_b1}' is a signed file, this script expects unsigned ELF files")
                return
            return
        _b5.seek(0)
        if _b2 and not os.path.exists(_b1 + ".bak"):
            shutil.copyfile(_b1, _b1 + ".bak")
            print(f"Backup created for '{_b1}'")
        _b7 = _u(_b5, _b3, _b4)
        if _b7:
            print(f"Patched '{_b1}'")
        else:
            print(f"Failed to patch '{_b1}'")

def _w(_c1):
    return int(_c1, 0)

def _x(_d1, _d2=0):
    try:
        return int(_d1, _d2) if isinstance(_d1, str) else int(_d1)
    except:
        return None

def _y(_e1, _e2):
    return (_e1 + (_e2 - 1)) & ~(_e2 - 1)

def _z(_f1, _f2):
    return _f1 & ~(_f2 - 1)

def _10(_g1):
    if _g1 <= 0:
        raise ValueError('math domain error')
    return len(bin(_g1)) - 3

def _11(_h1, _h2):
    return _h1[0] <= _h2[1] and _h1[1] <= _h2[0]

def _12(_i1, _i2):
    _i3 = _i1.tell()
    try:
        _i4 = _i1.read(len(_i2))
    except:
        return False
    finally:
        _i1.seek(_i3)
    return _i4 == _i2

def _13(_j1):
    _j2, _j3, _j4 = (_j1 >> 8) & 0xFF, _j1 & 0xFF, 0
    _j2 = 10 * (_j2 >> 4) + (_j2 & 0xF)
    _j3 = 10 * (_j3 >> 4) + (_j3 & 0xF)
    return '{0:d}.{1:02d}.{2:03d}'.format(_j2, _j3, _j4)

def _14(_k1):
    return hashlib.sha256(_k1).digest()

def _15(_l1, _l2):
    return hmac.new(key=_l1, msg=_l2, digestmod=hashlib.sha256).digest()

class _16(Exception):
    def __init__(self, _m1):
        self.msg = _m1
    def __str__(self):
        return repr(self.msg)

class _17(object):
    FMT = b'<4s5B6xB'
    EX_FMT = b'<2HI3QI6H'
    MAGIC = b'\x7fELF'
    CLASS64 = 0x2
    DATA2LSB = 0x1
    EM_X86_64 = 0x3E
    EV_CURRENT = 0x1
    ET_EXEC = 0x2
    ET_SCE_EXEC = 0xFE00
    ET_SCE_EXEC_ASLR = 0xFE10
    ET_SCE_DYNAMIC = 0xFE18
    def __init__(self):
        self.magic = None
        self.machine_class = None
        self.data_encoding = None
        self.version = None
        self.os_abi = None
        self.abi_version = None
        self.nident_size = None
        self.type = None
        self.machine = None
        self.version = None
        self.entry = None
        self.phoff = None
        self.shoff = None
        self.flags = None
        self.ehsize = None
        self.phentsize = None
        self.phnum = None
        self.shentsize = None
        self.shnum = None
        self.shstridx = None
    def load(self, _n1):
        if not _12(_n1, _17.MAGIC):
            raise _16('Invalid magic.')
        self.magic, self.machine_class, self.data_encoding, self.version, self.os_abi, self.abi_version, self.nident_size = struct.unpack(_17.FMT, _n1.read(struct.calcsize(_17.FMT)))
        if self.machine_class != _17.CLASS64 or self.data_encoding != _17.DATA2LSB:
            raise _16('Unsupported class or data encoding.')
        self.type, self.machine, self.version, self.entry, self.phoff, self.shoff, self.flags, self.ehsize, self.phentsize, self.phnum, self.shentsize, self.shnum, self.shstridx = struct.unpack(_17.EX_FMT, _n1.read(struct.calcsize(_17.EX_FMT)))
        if self.machine != _17.EM_X86_64 or self.version != _17.EV_CURRENT:
            raise _16('Unsupported machine type or version.')
        if self.phentsize != struct.calcsize(_18.FMT) or (self.shentsize > 0 and self.shentsize != struct.calcsize(_19.FMT)):
            raise _16('Unsupported header entry size.')
        if self.type not in [_17.ET_EXEC, _17.ET_SCE_EXEC, _17.ET_SCE_EXEC_ASLR, _17.ET_SCE_DYNAMIC]:
            raise _16('Unsupported type.')
    def save(self, _o1):
        _o1.write(struct.pack(_17.FMT, self.magic, self.machine_class, self.data_encoding, self.version, self.os_abi, self.abi_version, self.nident_size))
        _o1.write(struct.pack(_17.EX_FMT, self.type, self.machine, self.version, self.entry, self.phoff, self.shoff, self.flags, self.ehsize, self.phentsize, self.phnum, self.shentsize, self.shnum, self.shstridx))
    def has_segments(self):
        return self.phentsize > 0 and self.phnum > 0
    def has_sections(self):
        return self.shentsize > 0 and self.shnum > 0

class _18(object):
    FMT = b'<2I6Q'
    PT_LOAD = 0x1
    PT_DYNAMIC = 0x2
    PT_INTERP = 0x3
    PT_TLS = 0x7
    PT_GNU_EH_FRAME = 0x6474E550
    PT_GNU_STACK = 0x6474E551
    PT_SCE_RELA = 0x60000000,
    PT_SCE_DYNLIBDATA = 0x61000000
    PT_SCE_PROCPARAM = 0x61000001
    PT_SCE_MODULE_PARAM = 0x61000002
    PT_SCE_RELRO = 0x61000010
    PT_SCE_COMMENT = 0x6FFFFF00
    PT_SCE_VERSION = 0x6FFFFF01
    PF_EXEC = 0x1
    PF_WRITE = 0x2
    PF_READ = 0x4
    PF_READ_EXEC = PF_READ | PF_EXEC
    PF_READ_WRITE = PF_READ | PF_WRITE
    def __init__(self, _p1):
        self.idx = _p1
        self.type = None
        self.flags = None
        self.offset = None
        self.vaddr = None
        self.paddr = None
        self.filesz = None
        self.memsz = None
        self.align = None
    def load(self, _q1):
        self.type, self.flags, self.offset, self.vaddr, self.paddr, self.filesz, self.memsz, self.align = struct.unpack(_18.FMT, _q1.read(struct.calcsize(_18.FMT)))
    def save(self, _r1):
        _r1.write(struct.pack(_18.FMT, self.type, self.flags, self.offset, self.vaddr, self.paddr, self.filesz, self.memsz, self.align))
    def name(self):
        if self.type == _18.PT_LOAD:
            if (self.flags & _18.PF_READ_EXEC) == _18.PF_READ_EXEC:
                return '.text'
            elif (self.flags & _18.PF_READ_WRITE) == _18.PF_READ_WRITE:
                return '.data'
            else:
                return '.load_{0:02}'.format(self.idx)
        else:
            return {
                    _18.PT_DYNAMIC: '.dynamic',
                    _18.PT_INTERP: '.interp',
                    _18.PT_TLS: '.tls',
                    _18.PT_GNU_EH_FRAME: '.eh_frame_hdr',
                    _18.PT_SCE_DYNLIBDATA: '.sce_dynlib_data',
                    _18.PT_SCE_PROCPARAM: '.sce_process_param',
                    _18.PT_SCE_MODULE_PARAM: '.sce_module_param',
                    _18.PT_SCE_COMMENT: '.sce_comment',
            }.get(self.type, None)
    def class_name(self):
        if (self.flags & _18.PF_READ_EXEC) == _18.PF_READ_EXEC:
            return 'CODE'
        else:
            return 'DATA'

class _19(object):
    FMT = b'<2I4Q2I2Q'
    def __init__(self, _s1):
        self.idx = _s1
        self.name = None
        self.type = None
        self.flags = None
        self.addr = None
        self.offset = None
        self.size = None
        self.link = None
        self.info = None
        self.align = None
        self.entsize = None
    def load(self, _t1):
        self.name, self.type, self.flags, self.addr, self.offset, self.size, self.link, self.info, self.align, self.entsize = struct.unpack(_19.FMT, _t1.read(struct.calcsize(_19.FMT)))
    def save(self, _u1):
        _u1.write(struct.pack(_19.FMT, self.name, self.type, self.flags, self.addr, self.offset, self.size, self.link, self.info, self.align, self.entsize))

class _1a(object):
    def __init__(self, **_v1):
        self.ehdr = None
        self.phdrs = None
        self.shdrs = None
        self.file_size = None
        self.digest = None
        self.segments = None
        self.sections = None
        self.ignore_shdrs = 'ignore_shdrs' in _v1 and _v1['ignore_shdrs']
    def load(self, _w1):
        _w2 = _w1.tell()
        _w3 = _w1.read()
        self.file_size = len(_w3)
        self.digest = _14(_w3)
        _w1.seek(_w2)
        self.ehdr = _17()
        self.ehdr.load(_w1)
        if self.ignore_shdrs:
            self.ehdr.shnum = 0
        self.phdrs = []
        self.segments = []
        if self.ehdr.has_segments():
            for _w4 in range(self.ehdr.phnum):
                _w1.seek(_w2 + self.ehdr.phoff + _w4 * self.ehdr.phentsize)
                _w5 = _18(_w4)
                _w5.load(_w1)
                self.phdrs.append(_w5)
                if _w5.filesz > 0:
                    _w1.seek(_w2 + _w5.offset)
                    _w3 = _w1.read(_w5.filesz)
                else:
                    _w3 = b''
                self.segments.append(_w3)
        self.shdrs = []
        self.sections = []
        if self.ehdr.has_sections():
            for _w4 in range(self.ehdr.shnum):
                _w1.seek(_w2 + self.ehdr.shoff + _w4 * self.ehdr.shentsize)
                _w6 = _19(_w4)
                _w6.load(_w1)
                self.shdrs.append(_w6)
                if _w5.filesz > 0:
                    _w1.seek(_w2 + _w6.offset)
                    _w3 = _w1.read(_w5.filesz)
                else:
                    _w3 = b''
                self.sections.append(_w3)
    def save(self, _x1, _x2=False):
        _x3 = _x1.tell()
        self.ehdr.save(_x1)
        if not _x2:
            if self.ehdr.has_sections():
                for _x4 in range(self.ehdr.shnum):
                    _x1.seek(_x3 + self.ehdr.shoff + _x4 * self.ehdr.shentsize)
                    _x5 = self.shdrs[_x4]
                    _x5.save(_x1)
        if self.ehdr.has_segments():
            for _x4 in range(self.ehdr.phnum):
                _x1.seek(_x3 + self.ehdr.phoff + _x4 * self.ehdr.phentsize)
                _x6 = self.phdrs[_x4]
                _x6.save(_x1)

_1b = 0x20
_1c = 0x100
_1d = 0x4000
_1e = 0x1000
_1f = 0x3
_1g = 0x13
_1h = 0xD
_1i = b'\0' * _1b
_1j = b'\0' * _1c

class _1k(object):
    FMT = b'<4Q'
    PROPS_ORDER_SHIFT = 0
    PROPS_ORDER_MASK = 0x1
    PROPS_ENCRYPTED_SHIFT = 1
    PROPS_ENCRYPTED_MASK = 0x1
    PROPS_SIGNED_SHIFT = 2
    PROPS_SIGNED_MASK = 0x1
    PROPS_COMPRESSED_SHIFT = 3
    PROPS_COMPRESSED_MASK = 0x1
    PROPS_WINDOW_BITS_SHIFT = 8
    PROPS_WINDOW_BITS_MASK = 0x7
    PROPS_HAS_BLOCKS_SHIFT = 11
    PROPS_HAS_BLOCKS_MASK = 0x1
    PROPS_BLOCK_SIZE_SHIFT = 12
    PROPS_BLOCK_SIZE_MASK = 0xF
    PROPS_HAS_DIGESTS_SHIFT = 16
    PROPS_HAS_DIGESTS_MASK = 0x1
    PROPS_HAS_EXTENTS_SHIFT = 17
    PROPS_HAS_EXTENTS_MASK = 0x1
    PROPS_HAS_META_SEGMENT_SHIFT = 20
    PROPS_HAS_META_SEGMENT_MASK = 0x1
    PROPS_SEGMENT_INDEX_SHIFT = 20
    PROPS_SEGMENT_INDEX_MASK = 0xFFFF
    PROPS_DEFAULT_BLOCK_SIZE = 0x1000
    PROPS_META_SEGMENT_MASK = 0xF0000
    def __init__(self, _y1):
        self.index = _y1
        self.props = None
        self.offset = None
        self.filesz = None
        self.memsz = None
        self.data = None
    def save(self, _z1):
        _z1.write(struct.pack(_1k.FMT, self.props, self.offset, self.filesz, self.memsz))
    @property
    def order(self):
        return (self.props >> _1k.PROPS_ORDER_SHIFT) & _1k.PROPS_ORDER_MASK
    @order.setter
    def order(self, _101):
        self.props &= ~(_1k.PROPS_ORDER_MASK << _1k.PROPS_ORDER_SHIFT)
        self.props |= (_101 & _1k.PROPS_ORDER_MASK) << _1k.PROPS_ORDER_SHIFT
    @property
    def encrypted(self):
        return ((self.props >> _1k.PROPS_ENCRYPTED_SHIFT) & _1k.PROPS_ENCRYPTED_MASK) != 0
    @encrypted.setter
    def encrypted(self, _111):
        self.props &= ~(_1k.PROPS_ENCRYPTED_MASK << _1k.PROPS_ENCRYPTED_SHIFT)
        if _111:
            self.props |= _1k.PROPS_ENCRYPTED_MASK << _1k.PROPS_ENCRYPTED_SHIFT
    @property
    def signed(self):
        return ((self.props >> _1k.PROPS_SIGNED_SHIFT) & _1k.PROPS_SIGNED_MASK) != 0
    @signed.setter
    def signed(self, _121):
        self.props &= ~(_1k.PROPS_SIGNED_MASK << _1k.PROPS_SIGNED_SHIFT)
        if _121:
            self.props |= _1k.PROPS_SIGNED_MASK << _1k.PROPS_SIGNED_SHIFT
    @property
    def compressed(self):
        return ((self.props >> _1k.PROPS_COMPRESSED_SHIFT) & _1k.PROPS_COMPRESSED_MASK) != 0
    @compressed.setter
    def compressed(self, _131):
        self.props &= ~(_1k.PROPS_COMPRESSED_MASK << _1k.PROPS_COMPRESSED_SHIFT)
        if _131:
            self.props |= _1k.PROPS_COMPRESSED_MASK << _1k.PROPS_COMPRESSED_SHIFT
    @property
    def has_blocks(self):
        return ((self.props >> _1k.PROPS_HAS_BLOCKS_SHIFT) & _1k.PROPS_HAS_BLOCKS_MASK) != 0
    @has_blocks.setter
    def has_blocks(self, _141):
        self.props &= ~(_1k.PROPS_HAS_BLOCKS_MASK << _1k.PROPS_HAS_BLOCKS_SHIFT)
        if _141:
            self.props |= _1k.PROPS_HAS_BLOCKS_MASK << _1k.PROPS_HAS_BLOCKS_SHIFT
    @property
    def has_digests(self):
        return ((self.props >> _1k.PROPS_HAS_DIGESTS_SHIFT) & _1k.PROPS_HAS_DIGESTS_MASK) != 0
    @has_digests.setter
    def has_digests(self, _151):
        self.props &= ~(_1k.PROPS_HAS_DIGESTS_MASK << _1k.PROPS_HAS_DIGESTS_SHIFT)
        if _151:
            self.props |= _1k.PROPS_HAS_DIGESTS_MASK << _1k.PROPS_HAS_DIGESTS_SHIFT
    @property
    def has_extents(self):
        return ((self.props >> _1k.PROPS_HAS_EXTENTS_SHIFT) & _1k.PROPS_HAS_EXTENTS_MASK) != 0
    @has_extents.setter
    def has_extents(self, _161):
        self.props &= ~(_1k.PROPS_HAS_EXTENTS_MASK << _1k.PROPS_HAS_EXTENTS_SHIFT)
        if _161:
            self.props |= _1k.PROPS_HAS_EXTENTS_MASK << _1k.PROPS_HAS_EXTENTS_SHIFT
    @property
    def has_meta_segment(self):
        return ((self.props >> _1k.PROPS_HAS_META_SEGMENT_SHIFT) & _1k.PROPS_HAS_META_SEGMENT_MASK) != 0
    @has_meta_segment.setter
    def has_meta_segment(self, _171):
        self.props &= ~(_1k.PROPS_HAS_META_SEGMENT_MASK << _1k.PROPS_HAS_META_SEGMENT_SHIFT)
        if _171:
            self.props |= _1k.PROPS_HAS_META_SEGMENT_MASK << _1k.PROPS_HAS_META_SEGMENT_SHIFT
    @property
    def wbits(self):
        return (self.props >> _1k.PROPS_WINDOW_BITS_SHIFT) & _1k.PROPS_WINDOW_BITS_MASK
    @wbits.setter
    def wbits(self, _181):
        self.props &= ~(_1k.PROPS_WINDOW_BITS_MASK << _1k.PROPS_WINDOW_BITS_SHIFT)
        self.props |= (_181 & _1k.PROPS_WINDOW_BITS_MASK) << _1k.PROPS_WINDOW_BITS_SHIFT
    @property
    def block_size(self):
        if self.has_blocks:
            return 1 << (12 + (self.props >> _1k.PROPS_BLOCK_SIZE_SHIFT) & _1k.PROPS_BLOCK_SIZE_MASK)
        else:
            return _1e
    @block_size.setter
    def block_size(self, _191):
        self.props &= ~(_1k.PROPS_BLOCK_SIZE_MASK << _1k.PROPS_BLOCK_SIZE_SHIFT)
        if self.has_blocks:
            _191 = _10(_191) - 12
        else:
            _191 = 0
        self.props |= (_191 & _1k.PROPS_BLOCK_SIZE_MASK) << _1k.PROPS_BLOCK_SIZE_SHIFT
    @property
    def segment_index(self):
        return (self.props >> _1k.PROPS_SEGMENT_INDEX_SHIFT) & _1k.PROPS_SEGMENT_INDEX_MASK
    @wbits.setter
    def segment_index(self, _1a1):
        self.props &= ~(_1k.PROPS_SEGMENT_INDEX_MASK << _1k.PROPS_SEGMENT_INDEX_SHIFT)
        self.props |= (_1a1 & _1k.PROPS_SEGMENT_INDEX_MASK) << _1k.PROPS_SEGMENT_INDEX_SHIFT
    def is_meta_segment(self):
        return (self.props & _1k.PROPS_META_SEGMENT_MASK) != 0
    def __repr__(self):
        return 'prs:0x{0:X} ofs:0x{1:X} fsz:0x{2:X} msz:0x{3:X}'.format(self.props, self.offset, self.filesz, self.memsz)

class _1l(object):
    FMT = b'<4Q32s'
    PTYPE_FAKE = 0x1
    PTYPE_NPDRM_EXEC = 0x4
    PTYPE_NPDRM_DYNLIB = 0x5
    PTYPE_SYSTEM_EXEC = 0x8
    PTYPE_SYSTEM_DYNLIB = 0x9
    PTYPE_HOST_KERNEL = 0xC
    PTYPE_SECURE_MODULE = 0xE
    PTYPE_SECURE_KERNEL = 0xF
    def __init__(self):
        self.paid = None
        self.ptype = None
        self.app_version = None
        self.fw_version = None
        self.digest = None
    def save(self, _1b1):
        _1b1.write(struct.pack(_1l.FMT, self.paid, self.ptype, self.app_version, self.fw_version, self.digest))

class _1m(object):
    FMT = b'<H14x19s13s'
    def __init__(self):
        self.type = _1f
        self.content_id = None
        self.random_pad = None
    def save(self, _1c1):
        if isinstance(self.content_id, str):
            _1c2 = self.content_id.encode('utf-8')
        else:
            _1c2 = self.content_id
        if isinstance(self.random_pad, str):
            _1c3 = self.random_pad.encode('utf-8')
        else:
            _1c3 = self.random_pad
        _1c4 = struct.pack(self.FMT, self.type, _1c2, _1c3)
        _1c1.write(_1c4)

class _1n(object):
    FMT = b'<80x'
    def __init__(self):
        pass
    def save(self, _1d1):
        _1d1.write(struct.pack(_1n.FMT))

class _1o(object):
    FMT = b'<48xI28x'
    def __init__(self):
        self.unk1 = None
    def save(self, _1e1):
        _1e1.write(struct.pack(_1o.FMT, self.unk1))

class _1p(object):
    COMMON_HEADER_FMT = b'<4s4B'
    EXT_HEADER_FMT = b'<I2HQ2H4x'
    MAGIC = b'\x4F\x15\x3D\x1D'
    VERSION = 0x00
    MODE = 0x01
    ENDIAN = 0x01
    ATTRIBS = 0x12
    KEY_TYPE = 0x101
    FLAGS_SEGMENT_SIGNED_SHIFT = 4
    FLAGS_SEGMENT_SIGNED_MASK = 0x7
    HAS_NPDRM = 1
    def __init__(self, _1f1, **_1f2):
        self.elf = _1f1
        self.magic = None
        self.version = None
        self.mode = None
        self.endian = None
        self.attribs = None
        self.key_type = None
        self.header_size = None
        self.meta_size = None
        self.file_size = None
        self.num_entries = None
        self.flags = None
        self.entries = None
        self.ex_info = None
        self.npdrm_control_block = None
        self.meta_blocks = None
        self.meta_footer = None
        self.signature = None
        self.version_data = None
        self.paid = _1f2['paid'] if 'paid' in _1f2 and not _1f2['paid'] is None else 0x3100000000000002
        self.ptype = _1f2['ptype'] if 'ptype' in _1f2 and not _1f2['ptype'] is None else _1l.PTYPE_FAKE
        self.app_version = _1f2['app_version'] if 'app_version' in _1f2 and not _1f2['app_version'] is None else 0
        self.fw_version = _1f2['fw_version'] if 'fw_version' in _1f2 and not _1f2['fw_version'] is None else 0
        self.auth_info = _1f2['auth_info'] if 'auth_info' in _1f2 and not _1f2['auth_info'] is None else None
    def _prepare(self):
        self.magic = _1p.MAGIC
        self.version = _1p.VERSION
        self.mode = _1p.MODE
        self.endian = _1p.ENDIAN
        self.attribs = _1p.ATTRIBS
        self.key_type = _1p.KEY_TYPE
        self.flags = 0x2
        _1g1 = 2
        self.flags |= (_1g1 & _1p.FLAGS_SEGMENT_SIGNED_MASK) << _1p.FLAGS_SEGMENT_SIGNED_SHIFT
        self.entries = []
        _1g2 = 0
        for _1g3 in range(self.elf.ehdr.phnum):
            _1g4 = self.elf.phdrs[_1g3]
            if _1g4.type == _18.PT_SCE_VERSION:
                self.version_data = self.elf.segments[_1g3]
            if not _1g4.type in [_18.PT_LOAD, _18.PT_SCE_RELRO, _18.PT_SCE_DYNLIBDATA, _18.PT_SCE_COMMENT]:
                continue
            _1g5 = _1k(_1g2)
            _1g5.props = 0
            _1g5.encrypted = False
            _1g5.signed = True
            _1g5.has_digests = True
            _1g5.segment_index = _1g2 + 1
            self.entries.append(_1g5)
            _1g6 = _1k(_1g2 + 1)
            _1g6.props = 0
            _1g6.encrypted = False
            _1g6.signed = True
            _1g6.has_blocks = True
            _1g6.block_size = _1d
            _1g6.segment_index = _1g3
            self.entries.append(_1g6)
            _1g2 += 2
        self.num_entries = len(self.entries)
        self.ex_info = _1l()
        self.ex_info.paid = self.paid
        self.ex_info.ptype = self.ptype
        self.ex_info.app_version = self.app_version
        self.ex_info.fw_version = self.fw_version
        self.ex_info.digest = self.elf.digest
        if _1p.HAS_NPDRM:
            self.npdrm_control_block = _1m()
            self.npdrm_control_block.content_id = b'\0' * _1g
            self.npdrm_control_block.random_pad = b'\0' * _1h
        self.header_size = struct.calcsize(_1p.COMMON_HEADER_FMT) + struct.calcsize(_1p.EXT_HEADER_FMT)
        self.header_size += self.num_entries * struct.calcsize(_1k.FMT)
        self.header_size += max(self.elf.ehdr.ehsize, self.elf.ehdr.phoff + self.elf.ehdr.phentsize * self.elf.ehdr.phnum)
        self.header_size = _y(self.header_size, 16)
        self.header_size += struct.calcsize(_1l.FMT)
        if _1p.HAS_NPDRM:
            self.header_size += struct.calcsize(_1m.FMT)
        self.meta_size = self.num_entries * struct.calcsize(_1n.FMT) + struct.calcsize(_1o.FMT) + _1c
        self.meta_blocks = []
        for _1g3 in range(self.num_entries):
            _1g7 = _1n()
            self.meta_blocks.append(_1g7)
        self.meta_footer = _1o()
        self.meta_footer.unk1 = 0x10000
        if not self.auth_info is None:
            self.signature = (struct.pack(b'<QQ', len(self.auth_info), self.ex_info.paid) + self.auth_info[8:]).ljust(_1c, b'\0')
        else:
            self.signature = _1j
        _1g2 = 0
        _1g8 = self.header_size + self.meta_size
        for _1g3 in range(self.elf.ehdr.phnum):
            _1g4 = self.elf.phdrs[_1g3]
            if not _1g4.type in [_18.PT_LOAD, _18.PT_SCE_RELRO, _18.PT_SCE_DYNLIBDATA, _18.PT_SCE_COMMENT]:
                continue
            print(('processing segment #{0:02}...'.format(_1g3)))
            _1g5, _1g6 = self.entries[_1g2], self.entries[_1g2 + 1]
            _1g9 = _y(_1g4.filesz, _1d) // _1d
            _1g5.data = _1i * _1g9
            _1g5.offset = _1g8
            _1g5.memsz = _1g5.filesz = len(_1g5.data)
            _1g8 += _1g5.filesz
            _1g8 = _y(_1g8, 16)
            _1g6.data = self.elf.segments[_1g3]
            _1g6.offset = _1g8
            _1g6.memsz = _1g6.filesz = _1g4.filesz
            _1g8 += _1g6.filesz
            _1g8 = _y(_1g8, 16)
            _1g2 += 2
        self.file_size = _1g8
    def save(self, _1h1):
        _1h2 = _1h1.tell()
        self._prepare()
        _1h1.write(struct.pack(_1p.COMMON_HEADER_FMT, self.magic, self.version, self.mode, self.endian, self.attribs))
        _1h1.write(struct.pack(_1p.EXT_HEADER_FMT, self.key_type, self.header_size, self.meta_size, self.file_size, self.num_entries, self.flags))
        for _1h3 in self.entries:
            _1h3.save(_1h1)
        _1h4 = _1h1.tell()
        _1h5 = max(self.elf.ehdr.ehsize, self.elf.ehdr.phoff + self.elf.ehdr.phentsize * self.elf.ehdr.phnum)
        _1h5 = _y(_1h5, 16)
        self.elf.save(_1h1, True)
        _1h1.seek(_1h4 + _1h5)
        self.ex_info.save(_1h1)
        if _1p.HAS_NPDRM:
            self.npdrm_control_block.save(_1h1)
        for _1h6 in self.meta_blocks:
            _1h6.save(_1h1)
        self.meta_footer.save(_1h1)
        if isinstance(self.signature, str):
            _1h7 = self.signature.encode('utf-8')
        else:
            _1h7 = self.signature
        _1h1.write(_1h7)
        for _1h3 in self.entries:
            _1h1.seek(_1h2 + _1h3.offset)
            if isinstance(_1h3.data, str):
                _1h8 = _1h3.data.encode('utf-8')
            else:
                _1h8 = _1h3.data
            _1h1.write(_1h8)
        if self.version_data:
            if isinstance(self.version_data, str):
                _1h9 = self.version_data.encode('utf-8')
            else:
                _1h9 = self.version_data
            if not self.version_data is None:
                _1h1.write(_1h9)

def _1q(_1i1, _1i2):
    _1i3 = 0x3100000000000002
    _1i4 = _1l.PTYPE_FAKE
    _1i5 = 0
    _1i6 = 0
    _1i7 = None
    print(f"Loading elf file: {_1i1}")
    try:
        with open(_1i1, 'rb') as _1i8:
            _1i9 = _1a(ignore_shdrs=True)
            _1i9.load(_1i8)
    except Exception as _1ia:
        traceback.print_exc()
        print(f"\nUnable to load elf file: {_1i1} ({_1ia})")
        return False
    print(f"Saving fake signed elf file: {_1i2}")
    try:
        with open(_1i2, 'wb') as _1i8:
            _1ib = _1p(_1i9, paid=_1i3, ptype=_1i4, app_version=_1i5, fw_version=_1i6, auth_info=_1i7)
            _1ib.save(_1i8)
    except Exception as _1ia:
        traceback.print_exc()
        print(f"\nUnable to save fself file: {_1i2} ({_1ia})")
        return False
    return True

def main():
    print("\n=================================")
    print("   AutoBackport v2.0 by Bendod")
    print("=================================")
    print("\n  Available PS5 SDK Presets:\n")
    print("  1.00\t 2.00\t 3.00")
    print("  4.00\t 5.00\t 6.00")
    print("  7.00\t 8.00\t 9.00")
    print("\n=================================\n")
    _j1 = input("Enter the desired SDK version (e.g., 4.00 for 4.03/4.50) : ").strip()
    print("")
    if _j1 not in _t:
        print(f"[Error] Unknown PS5 SDK Preset: '{_j1}'")
        print(f"Available versions: {', '.join(_t.keys())}")
        sys.exit(1)
    _j2 = _t[_j1]
    _j3 = 0x09040001
    _j4 = os.getcwd()
    _j5 = True
    print("--- Restoring backups (.esbak) ---")
    _j6 = []
    for _j7, _, _j8 in os.walk(_j4):
        for _j9 in _j8:
            if _j9.endswith(".prx.esbak") or _j9.endswith("eboot.bin.esbak"):
                _j6.append(os.path.join(_j7, _j9))
    for _ja in _j6:
        if _ja.endswith(".prx.esbak"):
            _jb = _ja[:-len(".prx.esbak")] + ".prx"
        else:
            _jb = _ja[:-len(".esbak")]
        try:
            print(f"Restoring {_ja} to {_jb}")
            shutil.move(_ja, _jb)
        except Exception as _jc:
            print(f"Failed to restore {_ja}: {_jc}")
    print("--- Backup restoration complete ---\n")
    print("--- Patching SDK versions ---")
    _jd = [
        os.path.join(_je, _jg)
        for _je, _jf, _jh in os.walk(_j4)
        for _jg in _jh if os.path.splitext(_jg)[1] in _s
    ]
    for _ja in _jd:
        try:
            if _ja.endswith(".bak") or _ja.endswith(".esbak"):
                continue
            print(f"Checking to patch: {_ja}")
            _v(_ja, _j5, _j2, _j3)
        except Exception as _jc:
            print(f"Failed to process {_ja} for patching: {_jc}")
    print("--- Patching complete ---\n")
    print("--- Creating Fake SELF files ---")
    print("PS5 Make Fake Self Script By EchoStretch")
    print("Requires LightningMods_ Updated Make Fself By Flatz\n")
    _ji = ("*.sprx", "*.prx", "*.elf", "*.self", "*eboot.bin")
    _jj = []
    for _j7, _, _j8 in os.walk(_j4):
        for _j9 in _j8:
            if any(fnmatch.fnmatch(_j9, _jk) for _jk in _ji):
                if not (_j9.endswith(".esbak") or _j9.endswith(".bak")):
                    _jj.append(os.path.join(_j7, _j9))
    _jl = []
    for _ja in _jj:
        print(f"Encrypting {_ja}...")
        _jm = _ja + ".estemp"
        _jn = _ja + ".esbak"
        if _1q(_ja, _jm):
            try:
                os.rename(_ja, _jn)
                print(f"Backed up {_ja} to {_jn}")
                _jl.append(_jm)
            except Exception as _jc:
                print(f"Failed to backup {_ja}: {_jc}")
        else:
            print(f"Skipping backup for failed encryption of {_ja}")
    print("--- FSELF creation complete ---\n")
    print("--- Renaming Temporary Files ---")
    for _jo in _jl:
        _jp = _jo[:-len(".estemp")]
        try:
            print(f"Renaming {_jo} to {_jp}")
            os.rename(_jo, _jp)
        except Exception as _jc:
            print(f"Failed to rename {_jo}: {_jc}")
    print("--- Renaming complete ---\n")
    print("--- Cleaning up .bak files ---")
    for _j7, _, _j8 in os.walk(_j4):
        for _j9 in _j8:
            if _j9.endswith(".bak"):
                _jq = os.path.join(_j7, _j9)
                try:
                    print(f"Deleting {_jq}")
                    os.remove(_jq)
                except Exception as _jc:
                    print(f"Failed to delete {_jq}: {_jc}")
    print("--- Cleanup complete ---\n")
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
