//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4instr_moth_p.h, Qt 6.12.0. Edited by hand
//  on 2026-11-25: added by hand, rituals for functions the generator leaves
//  out: 1. Kept as it is when the generator runs again.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4instr_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Type QV4::Moth::Instr::wideInstructionType(Type t)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::Type ritual_ZN3QV44Moth5Instr19wideInstructionTypeENS1_4TypeE(
    QV4::Moth::Instr::Type t) {
  return QV4::Moth::Instr::wideInstructionType(t);
}

//  Type QV4::Moth::Instr::narrowInstructionType(Type t)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::Type ritual_ZN3QV44Moth5Instr21narrowInstructionTypeENS1_4TypeE(
    QV4::Moth::Instr::Type t) {
  return QV4::Moth::Instr::narrowInstructionType(t);
}

//  bool QV4::Moth::Instr::isWide(Type t)
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV44Moth5Instr6isWideENS1_4TypeE(QV4::Moth::Instr::Type t) {
  return QV4::Moth::Instr::isWide(t);
}

//  bool QV4::Moth::Instr::isNarrow(Type t)
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV44Moth5Instr8isNarrowENS1_4TypeE(QV4::Moth::Instr::Type t) {
  return QV4::Moth::Instr::isNarrow(t);
}

//  int QV4::Moth::Instr::encodedLength(Type t)
extern "C" Q_DECL_EXPORT
int ritual_ZN3QV44Moth5Instr13encodedLengthENS1_4TypeE(
    QV4::Moth::Instr::Type t) {
  return QV4::Moth::Instr::encodedLength(t);
}

//  Type QV4::Moth::Instr::unpack(const uchar *c)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::Type ritual_ZN3QV44Moth5Instr6unpackEPKh(const uchar *c) {
  return QV4::Moth::Instr::unpack(c);
}

//  QV4::Moth::Instr::~Instr()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth5InstrD1Ev(QV4::Moth::Instr *self) {
  delete self;
}

//  static uchar *QV4::Moth::Instr::pack(uchar *c, Type t)
extern "C" Q_DECL_EXPORT
uchar *ritual_ZN3QV44Moth5Instr4packEPhNS1_4TypeE(
    uchar *c,
    int t) {
  return QV4::Moth::Instr::pack(
      c, static_cast<QV4::Moth::Instr::Type>(t));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::Instr::Instr()
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr *ritual_ZN3QV44Moth5InstrC1Ev() {
  return new QV4::Moth::Instr();
}

//  QV4::Moth::Instr::Instr(const QV4::Moth::Instr &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr *ritual_ZN3QV44Moth5InstrC1ERKS1_(
    const QV4::Moth::Instr *other) {
  return new QV4::Moth::Instr(*other);
}

//  reads the data member instr_Nop QV4::Moth::Instr::Nop
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Nop *ritual_get_3QV44Moth5Instr3Nop(
    QV4::Moth::Instr *self) {
  return &self->Nop;
}

//  writes the data member instr_Nop QV4::Moth::Instr::Nop
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr3Nop(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Nop *value) {
  self->Nop = *value;
}

//  reads the data member instr_Ret QV4::Moth::Instr::Ret
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Ret *ritual_get_3QV44Moth5Instr3Ret(
    QV4::Moth::Instr *self) {
  return &self->Ret;
}

//  writes the data member instr_Ret QV4::Moth::Instr::Ret
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr3Ret(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Ret *value) {
  self->Ret = *value;
}

//  reads the data member instr_LoadConst QV4::Moth::Instr::LoadConst
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadConst *ritual_get_3QV44Moth5Instr9LoadConst(
    QV4::Moth::Instr *self) {
  return &self->LoadConst;
}

//  writes the data member instr_LoadConst QV4::Moth::Instr::LoadConst
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr9LoadConst(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadConst *value) {
  self->LoadConst = *value;
}

//  reads the data member instr_LoadZero QV4::Moth::Instr::LoadZero
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadZero *ritual_get_3QV44Moth5Instr8LoadZero(
    QV4::Moth::Instr *self) {
  return &self->LoadZero;
}

//  writes the data member instr_LoadZero QV4::Moth::Instr::LoadZero
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr8LoadZero(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadZero *value) {
  self->LoadZero = *value;
}

//  reads the data member instr_LoadTrue QV4::Moth::Instr::LoadTrue
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadTrue *ritual_get_3QV44Moth5Instr8LoadTrue(
    QV4::Moth::Instr *self) {
  return &self->LoadTrue;
}

//  writes the data member instr_LoadTrue QV4::Moth::Instr::LoadTrue
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr8LoadTrue(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadTrue *value) {
  self->LoadTrue = *value;
}

//  reads the data member instr_LoadFalse QV4::Moth::Instr::LoadFalse
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadFalse *ritual_get_3QV44Moth5Instr9LoadFalse(
    QV4::Moth::Instr *self) {
  return &self->LoadFalse;
}

//  writes the data member instr_LoadFalse QV4::Moth::Instr::LoadFalse
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr9LoadFalse(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadFalse *value) {
  self->LoadFalse = *value;
}

//  reads the data member instr_LoadNull QV4::Moth::Instr::LoadNull
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadNull *ritual_get_3QV44Moth5Instr8LoadNull(
    QV4::Moth::Instr *self) {
  return &self->LoadNull;
}

//  writes the data member instr_LoadNull QV4::Moth::Instr::LoadNull
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr8LoadNull(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadNull *value) {
  self->LoadNull = *value;
}

//  reads the data member instr_LoadUndefined QV4::Moth::Instr::LoadUndefined
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadUndefined *ritual_get_3QV44Moth5Instr13LoadUndefined(
    QV4::Moth::Instr *self) {
  return &self->LoadUndefined;
}

//  writes the data member instr_LoadUndefined
//      QV4::Moth::Instr::LoadUndefined
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr13LoadUndefined(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadUndefined *value) {
  self->LoadUndefined = *value;
}

//  reads the data member instr_LoadInt QV4::Moth::Instr::LoadInt
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadInt *ritual_get_3QV44Moth5Instr7LoadInt(
    QV4::Moth::Instr *self) {
  return &self->LoadInt;
}

//  writes the data member instr_LoadInt QV4::Moth::Instr::LoadInt
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr7LoadInt(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadInt *value) {
  self->LoadInt = *value;
}

//  reads the data member instr_LoadRuntimeString
//      QV4::Moth::Instr::LoadRuntimeString
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadRuntimeString *ritual_get_3QV44Moth5Instr17LoadRuntimeString(
    QV4::Moth::Instr *self) {
  return &self->LoadRuntimeString;
}

//  writes the data member instr_LoadRuntimeString
//      QV4::Moth::Instr::LoadRuntimeString
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr17LoadRuntimeString(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadRuntimeString *value) {
  self->LoadRuntimeString = *value;
}

//  reads the data member instr_MoveConst QV4::Moth::Instr::MoveConst
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_MoveConst *ritual_get_3QV44Moth5Instr9MoveConst(
    QV4::Moth::Instr *self) {
  return &self->MoveConst;
}

//  writes the data member instr_MoveConst QV4::Moth::Instr::MoveConst
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr9MoveConst(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_MoveConst *value) {
  self->MoveConst = *value;
}

//  reads the data member instr_LoadReg QV4::Moth::Instr::LoadReg
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadReg *ritual_get_3QV44Moth5Instr7LoadReg(
    QV4::Moth::Instr *self) {
  return &self->LoadReg;
}

//  writes the data member instr_LoadReg QV4::Moth::Instr::LoadReg
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr7LoadReg(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadReg *value) {
  self->LoadReg = *value;
}

//  reads the data member instr_StoreReg QV4::Moth::Instr::StoreReg
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_StoreReg *ritual_get_3QV44Moth5Instr8StoreReg(
    QV4::Moth::Instr *self) {
  return &self->StoreReg;
}

//  writes the data member instr_StoreReg QV4::Moth::Instr::StoreReg
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr8StoreReg(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_StoreReg *value) {
  self->StoreReg = *value;
}

//  reads the data member instr_MoveReg QV4::Moth::Instr::MoveReg
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_MoveReg *ritual_get_3QV44Moth5Instr7MoveReg(
    QV4::Moth::Instr *self) {
  return &self->MoveReg;
}

//  writes the data member instr_MoveReg QV4::Moth::Instr::MoveReg
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr7MoveReg(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_MoveReg *value) {
  self->MoveReg = *value;
}

//  reads the data member instr_LoadImport QV4::Moth::Instr::LoadImport
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadImport *ritual_get_3QV44Moth5Instr10LoadImport(
    QV4::Moth::Instr *self) {
  return &self->LoadImport;
}

//  writes the data member instr_LoadImport QV4::Moth::Instr::LoadImport
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr10LoadImport(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadImport *value) {
  self->LoadImport = *value;
}

//  reads the data member instr_LoadLocal QV4::Moth::Instr::LoadLocal
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadLocal *ritual_get_3QV44Moth5Instr9LoadLocal(
    QV4::Moth::Instr *self) {
  return &self->LoadLocal;
}

//  writes the data member instr_LoadLocal QV4::Moth::Instr::LoadLocal
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr9LoadLocal(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadLocal *value) {
  self->LoadLocal = *value;
}

//  reads the data member instr_StoreLocal QV4::Moth::Instr::StoreLocal
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_StoreLocal *ritual_get_3QV44Moth5Instr10StoreLocal(
    QV4::Moth::Instr *self) {
  return &self->StoreLocal;
}

//  writes the data member instr_StoreLocal QV4::Moth::Instr::StoreLocal
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr10StoreLocal(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_StoreLocal *value) {
  self->StoreLocal = *value;
}

//  reads the data member instr_LoadScopedLocal
//      QV4::Moth::Instr::LoadScopedLocal
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadScopedLocal *ritual_get_3QV44Moth5Instr15LoadScopedLocal(
    QV4::Moth::Instr *self) {
  return &self->LoadScopedLocal;
}

//  writes the data member instr_LoadScopedLocal
//      QV4::Moth::Instr::LoadScopedLocal
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr15LoadScopedLocal(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadScopedLocal *value) {
  self->LoadScopedLocal = *value;
}

//  reads the data member instr_StoreScopedLocal
//      QV4::Moth::Instr::StoreScopedLocal
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_StoreScopedLocal *ritual_get_3QV44Moth5Instr16StoreScopedLocal(
    QV4::Moth::Instr *self) {
  return &self->StoreScopedLocal;
}

//  writes the data member instr_StoreScopedLocal
//      QV4::Moth::Instr::StoreScopedLocal
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr16StoreScopedLocal(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_StoreScopedLocal *value) {
  self->StoreScopedLocal = *value;
}

//  reads the data member instr_MoveRegExp QV4::Moth::Instr::MoveRegExp
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_MoveRegExp *ritual_get_3QV44Moth5Instr10MoveRegExp(
    QV4::Moth::Instr *self) {
  return &self->MoveRegExp;
}

//  writes the data member instr_MoveRegExp QV4::Moth::Instr::MoveRegExp
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr10MoveRegExp(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_MoveRegExp *value) {
  self->MoveRegExp = *value;
}

//  reads the data member instr_LoadClosure QV4::Moth::Instr::LoadClosure
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadClosure *ritual_get_3QV44Moth5Instr11LoadClosure(
    QV4::Moth::Instr *self) {
  return &self->LoadClosure;
}

//  writes the data member instr_LoadClosure QV4::Moth::Instr::LoadClosure
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr11LoadClosure(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadClosure *value) {
  self->LoadClosure = *value;
}

//  reads the data member instr_LoadName QV4::Moth::Instr::LoadName
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadName *ritual_get_3QV44Moth5Instr8LoadName(
    QV4::Moth::Instr *self) {
  return &self->LoadName;
}

//  writes the data member instr_LoadName QV4::Moth::Instr::LoadName
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr8LoadName(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadName *value) {
  self->LoadName = *value;
}

//  reads the data member instr_LoadGlobalLookup
//      QV4::Moth::Instr::LoadGlobalLookup
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadGlobalLookup *ritual_get_3QV44Moth5Instr16LoadGlobalLookup(
    QV4::Moth::Instr *self) {
  return &self->LoadGlobalLookup;
}

//  writes the data member instr_LoadGlobalLookup
//      QV4::Moth::Instr::LoadGlobalLookup
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr16LoadGlobalLookup(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadGlobalLookup *value) {
  self->LoadGlobalLookup = *value;
}

//  reads the data member instr_LoadQmlContextPropertyLookup
//      QV4::Moth::Instr::LoadQmlContextPropertyLookup
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadQmlContextPropertyLookup *ritual_get_3QV44Moth5Instr28LoadQmlContextPropertyLookup(
    QV4::Moth::Instr *self) {
  return &self->LoadQmlContextPropertyLookup;
}

//  writes the data member instr_LoadQmlContextPropertyLookup
//      QV4::Moth::Instr::LoadQmlContextPropertyLookup
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr28LoadQmlContextPropertyLookup(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadQmlContextPropertyLookup *value) {
  self->LoadQmlContextPropertyLookup = *value;
}

//  reads the data member instr_StoreNameSloppy
//      QV4::Moth::Instr::StoreNameSloppy
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_StoreNameSloppy *ritual_get_3QV44Moth5Instr15StoreNameSloppy(
    QV4::Moth::Instr *self) {
  return &self->StoreNameSloppy;
}

//  writes the data member instr_StoreNameSloppy
//      QV4::Moth::Instr::StoreNameSloppy
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr15StoreNameSloppy(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_StoreNameSloppy *value) {
  self->StoreNameSloppy = *value;
}

//  reads the data member instr_StoreNameStrict
//      QV4::Moth::Instr::StoreNameStrict
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_StoreNameStrict *ritual_get_3QV44Moth5Instr15StoreNameStrict(
    QV4::Moth::Instr *self) {
  return &self->StoreNameStrict;
}

//  writes the data member instr_StoreNameStrict
//      QV4::Moth::Instr::StoreNameStrict
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr15StoreNameStrict(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_StoreNameStrict *value) {
  self->StoreNameStrict = *value;
}

//  reads the data member instr_LoadElement QV4::Moth::Instr::LoadElement
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadElement *ritual_get_3QV44Moth5Instr11LoadElement(
    QV4::Moth::Instr *self) {
  return &self->LoadElement;
}

//  writes the data member instr_LoadElement QV4::Moth::Instr::LoadElement
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr11LoadElement(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadElement *value) {
  self->LoadElement = *value;
}

//  reads the data member instr_StoreElement QV4::Moth::Instr::StoreElement
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_StoreElement *ritual_get_3QV44Moth5Instr12StoreElement(
    QV4::Moth::Instr *self) {
  return &self->StoreElement;
}

//  writes the data member instr_StoreElement QV4::Moth::Instr::StoreElement
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr12StoreElement(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_StoreElement *value) {
  self->StoreElement = *value;
}

//  reads the data member instr_LoadProperty QV4::Moth::Instr::LoadProperty
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadProperty *ritual_get_3QV44Moth5Instr12LoadProperty(
    QV4::Moth::Instr *self) {
  return &self->LoadProperty;
}

//  writes the data member instr_LoadProperty QV4::Moth::Instr::LoadProperty
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr12LoadProperty(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadProperty *value) {
  self->LoadProperty = *value;
}

//  reads the data member instr_LoadOptionalProperty
//      QV4::Moth::Instr::LoadOptionalProperty
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadOptionalProperty *ritual_get_3QV44Moth5Instr20LoadOptionalProperty(
    QV4::Moth::Instr *self) {
  return &self->LoadOptionalProperty;
}

//  writes the data member instr_LoadOptionalProperty
//      QV4::Moth::Instr::LoadOptionalProperty
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr20LoadOptionalProperty(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadOptionalProperty *value) {
  self->LoadOptionalProperty = *value;
}

//  reads the data member instr_GetLookup QV4::Moth::Instr::GetLookup
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_GetLookup *ritual_get_3QV44Moth5Instr9GetLookup(
    QV4::Moth::Instr *self) {
  return &self->GetLookup;
}

//  writes the data member instr_GetLookup QV4::Moth::Instr::GetLookup
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr9GetLookup(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_GetLookup *value) {
  self->GetLookup = *value;
}

//  reads the data member instr_GetOptionalLookup
//      QV4::Moth::Instr::GetOptionalLookup
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_GetOptionalLookup *ritual_get_3QV44Moth5Instr17GetOptionalLookup(
    QV4::Moth::Instr *self) {
  return &self->GetOptionalLookup;
}

//  writes the data member instr_GetOptionalLookup
//      QV4::Moth::Instr::GetOptionalLookup
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr17GetOptionalLookup(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_GetOptionalLookup *value) {
  self->GetOptionalLookup = *value;
}

//  reads the data member instr_StoreProperty QV4::Moth::Instr::StoreProperty
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_StoreProperty *ritual_get_3QV44Moth5Instr13StoreProperty(
    QV4::Moth::Instr *self) {
  return &self->StoreProperty;
}

//  writes the data member instr_StoreProperty
//      QV4::Moth::Instr::StoreProperty
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr13StoreProperty(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_StoreProperty *value) {
  self->StoreProperty = *value;
}

//  reads the data member instr_SetLookup QV4::Moth::Instr::SetLookup
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_SetLookup *ritual_get_3QV44Moth5Instr9SetLookup(
    QV4::Moth::Instr *self) {
  return &self->SetLookup;
}

//  writes the data member instr_SetLookup QV4::Moth::Instr::SetLookup
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr9SetLookup(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_SetLookup *value) {
  self->SetLookup = *value;
}

//  reads the data member instr_LoadSuperProperty
//      QV4::Moth::Instr::LoadSuperProperty
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadSuperProperty *ritual_get_3QV44Moth5Instr17LoadSuperProperty(
    QV4::Moth::Instr *self) {
  return &self->LoadSuperProperty;
}

//  writes the data member instr_LoadSuperProperty
//      QV4::Moth::Instr::LoadSuperProperty
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr17LoadSuperProperty(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadSuperProperty *value) {
  self->LoadSuperProperty = *value;
}

//  reads the data member instr_StoreSuperProperty
//      QV4::Moth::Instr::StoreSuperProperty
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_StoreSuperProperty *ritual_get_3QV44Moth5Instr18StoreSuperProperty(
    QV4::Moth::Instr *self) {
  return &self->StoreSuperProperty;
}

//  writes the data member instr_StoreSuperProperty
//      QV4::Moth::Instr::StoreSuperProperty
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr18StoreSuperProperty(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_StoreSuperProperty *value) {
  self->StoreSuperProperty = *value;
}

//  reads the data member instr_ConvertThisToObject
//      QV4::Moth::Instr::ConvertThisToObject
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_ConvertThisToObject *ritual_get_3QV44Moth5Instr19ConvertThisToObject(
    QV4::Moth::Instr *self) {
  return &self->ConvertThisToObject;
}

//  writes the data member instr_ConvertThisToObject
//      QV4::Moth::Instr::ConvertThisToObject
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr19ConvertThisToObject(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_ConvertThisToObject *value) {
  self->ConvertThisToObject = *value;
}

//  reads the data member instr_ToObject QV4::Moth::Instr::ToObject
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_ToObject *ritual_get_3QV44Moth5Instr8ToObject(
    QV4::Moth::Instr *self) {
  return &self->ToObject;
}

//  writes the data member instr_ToObject QV4::Moth::Instr::ToObject
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr8ToObject(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_ToObject *value) {
  self->ToObject = *value;
}

//  reads the data member instr_Jump QV4::Moth::Instr::Jump
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Jump *ritual_get_3QV44Moth5Instr4Jump(
    QV4::Moth::Instr *self) {
  return &self->Jump;
}

//  writes the data member instr_Jump QV4::Moth::Instr::Jump
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr4Jump(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Jump *value) {
  self->Jump = *value;
}

//  reads the data member instr_JumpTrue QV4::Moth::Instr::JumpTrue
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_JumpTrue *ritual_get_3QV44Moth5Instr8JumpTrue(
    QV4::Moth::Instr *self) {
  return &self->JumpTrue;
}

//  writes the data member instr_JumpTrue QV4::Moth::Instr::JumpTrue
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr8JumpTrue(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_JumpTrue *value) {
  self->JumpTrue = *value;
}

//  reads the data member instr_JumpFalse QV4::Moth::Instr::JumpFalse
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_JumpFalse *ritual_get_3QV44Moth5Instr9JumpFalse(
    QV4::Moth::Instr *self) {
  return &self->JumpFalse;
}

//  writes the data member instr_JumpFalse QV4::Moth::Instr::JumpFalse
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr9JumpFalse(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_JumpFalse *value) {
  self->JumpFalse = *value;
}

//  reads the data member instr_JumpNoException
//      QV4::Moth::Instr::JumpNoException
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_JumpNoException *ritual_get_3QV44Moth5Instr15JumpNoException(
    QV4::Moth::Instr *self) {
  return &self->JumpNoException;
}

//  writes the data member instr_JumpNoException
//      QV4::Moth::Instr::JumpNoException
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr15JumpNoException(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_JumpNoException *value) {
  self->JumpNoException = *value;
}

//  reads the data member instr_JumpNotUndefined
//      QV4::Moth::Instr::JumpNotUndefined
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_JumpNotUndefined *ritual_get_3QV44Moth5Instr16JumpNotUndefined(
    QV4::Moth::Instr *self) {
  return &self->JumpNotUndefined;
}

//  writes the data member instr_JumpNotUndefined
//      QV4::Moth::Instr::JumpNotUndefined
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr16JumpNotUndefined(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_JumpNotUndefined *value) {
  self->JumpNotUndefined = *value;
}

//  reads the data member instr_CheckException
//      QV4::Moth::Instr::CheckException
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CheckException *ritual_get_3QV44Moth5Instr14CheckException(
    QV4::Moth::Instr *self) {
  return &self->CheckException;
}

//  writes the data member instr_CheckException
//      QV4::Moth::Instr::CheckException
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr14CheckException(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CheckException *value) {
  self->CheckException = *value;
}

//  reads the data member instr_CmpEqNull QV4::Moth::Instr::CmpEqNull
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpEqNull *ritual_get_3QV44Moth5Instr9CmpEqNull(
    QV4::Moth::Instr *self) {
  return &self->CmpEqNull;
}

//  writes the data member instr_CmpEqNull QV4::Moth::Instr::CmpEqNull
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr9CmpEqNull(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CmpEqNull *value) {
  self->CmpEqNull = *value;
}

//  reads the data member instr_CmpNeNull QV4::Moth::Instr::CmpNeNull
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpNeNull *ritual_get_3QV44Moth5Instr9CmpNeNull(
    QV4::Moth::Instr *self) {
  return &self->CmpNeNull;
}

//  writes the data member instr_CmpNeNull QV4::Moth::Instr::CmpNeNull
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr9CmpNeNull(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CmpNeNull *value) {
  self->CmpNeNull = *value;
}

//  reads the data member instr_CmpEqInt QV4::Moth::Instr::CmpEqInt
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpEqInt *ritual_get_3QV44Moth5Instr8CmpEqInt(
    QV4::Moth::Instr *self) {
  return &self->CmpEqInt;
}

//  writes the data member instr_CmpEqInt QV4::Moth::Instr::CmpEqInt
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr8CmpEqInt(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CmpEqInt *value) {
  self->CmpEqInt = *value;
}

//  reads the data member instr_CmpNeInt QV4::Moth::Instr::CmpNeInt
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpNeInt *ritual_get_3QV44Moth5Instr8CmpNeInt(
    QV4::Moth::Instr *self) {
  return &self->CmpNeInt;
}

//  writes the data member instr_CmpNeInt QV4::Moth::Instr::CmpNeInt
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr8CmpNeInt(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CmpNeInt *value) {
  self->CmpNeInt = *value;
}

//  reads the data member instr_CmpEq QV4::Moth::Instr::CmpEq
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpEq *ritual_get_3QV44Moth5Instr5CmpEq(
    QV4::Moth::Instr *self) {
  return &self->CmpEq;
}

//  writes the data member instr_CmpEq QV4::Moth::Instr::CmpEq
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr5CmpEq(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CmpEq *value) {
  self->CmpEq = *value;
}

//  reads the data member instr_CmpNe QV4::Moth::Instr::CmpNe
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpNe *ritual_get_3QV44Moth5Instr5CmpNe(
    QV4::Moth::Instr *self) {
  return &self->CmpNe;
}

//  writes the data member instr_CmpNe QV4::Moth::Instr::CmpNe
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr5CmpNe(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CmpNe *value) {
  self->CmpNe = *value;
}

//  reads the data member instr_CmpGt QV4::Moth::Instr::CmpGt
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpGt *ritual_get_3QV44Moth5Instr5CmpGt(
    QV4::Moth::Instr *self) {
  return &self->CmpGt;
}

//  writes the data member instr_CmpGt QV4::Moth::Instr::CmpGt
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr5CmpGt(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CmpGt *value) {
  self->CmpGt = *value;
}

//  reads the data member instr_CmpGe QV4::Moth::Instr::CmpGe
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpGe *ritual_get_3QV44Moth5Instr5CmpGe(
    QV4::Moth::Instr *self) {
  return &self->CmpGe;
}

//  writes the data member instr_CmpGe QV4::Moth::Instr::CmpGe
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr5CmpGe(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CmpGe *value) {
  self->CmpGe = *value;
}

//  reads the data member instr_CmpLt QV4::Moth::Instr::CmpLt
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpLt *ritual_get_3QV44Moth5Instr5CmpLt(
    QV4::Moth::Instr *self) {
  return &self->CmpLt;
}

//  writes the data member instr_CmpLt QV4::Moth::Instr::CmpLt
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr5CmpLt(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CmpLt *value) {
  self->CmpLt = *value;
}

//  reads the data member instr_CmpLe QV4::Moth::Instr::CmpLe
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpLe *ritual_get_3QV44Moth5Instr5CmpLe(
    QV4::Moth::Instr *self) {
  return &self->CmpLe;
}

//  writes the data member instr_CmpLe QV4::Moth::Instr::CmpLe
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr5CmpLe(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CmpLe *value) {
  self->CmpLe = *value;
}

//  reads the data member instr_CmpStrictEqual
//      QV4::Moth::Instr::CmpStrictEqual
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpStrictEqual *ritual_get_3QV44Moth5Instr14CmpStrictEqual(
    QV4::Moth::Instr *self) {
  return &self->CmpStrictEqual;
}

//  writes the data member instr_CmpStrictEqual
//      QV4::Moth::Instr::CmpStrictEqual
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr14CmpStrictEqual(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CmpStrictEqual *value) {
  self->CmpStrictEqual = *value;
}

//  reads the data member instr_CmpStrictNotEqual
//      QV4::Moth::Instr::CmpStrictNotEqual
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpStrictNotEqual *ritual_get_3QV44Moth5Instr17CmpStrictNotEqual(
    QV4::Moth::Instr *self) {
  return &self->CmpStrictNotEqual;
}

//  writes the data member instr_CmpStrictNotEqual
//      QV4::Moth::Instr::CmpStrictNotEqual
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr17CmpStrictNotEqual(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CmpStrictNotEqual *value) {
  self->CmpStrictNotEqual = *value;
}

//  reads the data member instr_CmpIn QV4::Moth::Instr::CmpIn
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpIn *ritual_get_3QV44Moth5Instr5CmpIn(
    QV4::Moth::Instr *self) {
  return &self->CmpIn;
}

//  writes the data member instr_CmpIn QV4::Moth::Instr::CmpIn
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr5CmpIn(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CmpIn *value) {
  self->CmpIn = *value;
}

//  reads the data member instr_CmpInstanceOf QV4::Moth::Instr::CmpInstanceOf
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CmpInstanceOf *ritual_get_3QV44Moth5Instr13CmpInstanceOf(
    QV4::Moth::Instr *self) {
  return &self->CmpInstanceOf;
}

//  writes the data member instr_CmpInstanceOf
//      QV4::Moth::Instr::CmpInstanceOf
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr13CmpInstanceOf(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CmpInstanceOf *value) {
  self->CmpInstanceOf = *value;
}

//  reads the data member instr_UNot QV4::Moth::Instr::UNot
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_UNot *ritual_get_3QV44Moth5Instr4UNot(
    QV4::Moth::Instr *self) {
  return &self->UNot;
}

//  writes the data member instr_UNot QV4::Moth::Instr::UNot
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr4UNot(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_UNot *value) {
  self->UNot = *value;
}

//  reads the data member instr_UPlus QV4::Moth::Instr::UPlus
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_UPlus *ritual_get_3QV44Moth5Instr5UPlus(
    QV4::Moth::Instr *self) {
  return &self->UPlus;
}

//  writes the data member instr_UPlus QV4::Moth::Instr::UPlus
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr5UPlus(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_UPlus *value) {
  self->UPlus = *value;
}

//  reads the data member instr_UMinus QV4::Moth::Instr::UMinus
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_UMinus *ritual_get_3QV44Moth5Instr6UMinus(
    QV4::Moth::Instr *self) {
  return &self->UMinus;
}

//  writes the data member instr_UMinus QV4::Moth::Instr::UMinus
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr6UMinus(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_UMinus *value) {
  self->UMinus = *value;
}

//  reads the data member instr_UCompl QV4::Moth::Instr::UCompl
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_UCompl *ritual_get_3QV44Moth5Instr6UCompl(
    QV4::Moth::Instr *self) {
  return &self->UCompl;
}

//  writes the data member instr_UCompl QV4::Moth::Instr::UCompl
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr6UCompl(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_UCompl *value) {
  self->UCompl = *value;
}

//  reads the data member instr_Increment QV4::Moth::Instr::Increment
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Increment *ritual_get_3QV44Moth5Instr9Increment(
    QV4::Moth::Instr *self) {
  return &self->Increment;
}

//  writes the data member instr_Increment QV4::Moth::Instr::Increment
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr9Increment(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Increment *value) {
  self->Increment = *value;
}

//  reads the data member instr_Decrement QV4::Moth::Instr::Decrement
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Decrement *ritual_get_3QV44Moth5Instr9Decrement(
    QV4::Moth::Instr *self) {
  return &self->Decrement;
}

//  writes the data member instr_Decrement QV4::Moth::Instr::Decrement
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr9Decrement(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Decrement *value) {
  self->Decrement = *value;
}

//  reads the data member instr_Add QV4::Moth::Instr::Add
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Add *ritual_get_3QV44Moth5Instr3Add(
    QV4::Moth::Instr *self) {
  return &self->Add;
}

//  writes the data member instr_Add QV4::Moth::Instr::Add
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr3Add(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Add *value) {
  self->Add = *value;
}

//  reads the data member instr_BitAnd QV4::Moth::Instr::BitAnd
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_BitAnd *ritual_get_3QV44Moth5Instr6BitAnd(
    QV4::Moth::Instr *self) {
  return &self->BitAnd;
}

//  writes the data member instr_BitAnd QV4::Moth::Instr::BitAnd
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr6BitAnd(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_BitAnd *value) {
  self->BitAnd = *value;
}

//  reads the data member instr_BitOr QV4::Moth::Instr::BitOr
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_BitOr *ritual_get_3QV44Moth5Instr5BitOr(
    QV4::Moth::Instr *self) {
  return &self->BitOr;
}

//  writes the data member instr_BitOr QV4::Moth::Instr::BitOr
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr5BitOr(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_BitOr *value) {
  self->BitOr = *value;
}

//  reads the data member instr_BitXor QV4::Moth::Instr::BitXor
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_BitXor *ritual_get_3QV44Moth5Instr6BitXor(
    QV4::Moth::Instr *self) {
  return &self->BitXor;
}

//  writes the data member instr_BitXor QV4::Moth::Instr::BitXor
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr6BitXor(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_BitXor *value) {
  self->BitXor = *value;
}

//  reads the data member instr_UShr QV4::Moth::Instr::UShr
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_UShr *ritual_get_3QV44Moth5Instr4UShr(
    QV4::Moth::Instr *self) {
  return &self->UShr;
}

//  writes the data member instr_UShr QV4::Moth::Instr::UShr
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr4UShr(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_UShr *value) {
  self->UShr = *value;
}

//  reads the data member instr_Shr QV4::Moth::Instr::Shr
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Shr *ritual_get_3QV44Moth5Instr3Shr(
    QV4::Moth::Instr *self) {
  return &self->Shr;
}

//  writes the data member instr_Shr QV4::Moth::Instr::Shr
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr3Shr(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Shr *value) {
  self->Shr = *value;
}

//  reads the data member instr_Shl QV4::Moth::Instr::Shl
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Shl *ritual_get_3QV44Moth5Instr3Shl(
    QV4::Moth::Instr *self) {
  return &self->Shl;
}

//  writes the data member instr_Shl QV4::Moth::Instr::Shl
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr3Shl(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Shl *value) {
  self->Shl = *value;
}

//  reads the data member instr_BitAndConst QV4::Moth::Instr::BitAndConst
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_BitAndConst *ritual_get_3QV44Moth5Instr11BitAndConst(
    QV4::Moth::Instr *self) {
  return &self->BitAndConst;
}

//  writes the data member instr_BitAndConst QV4::Moth::Instr::BitAndConst
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr11BitAndConst(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_BitAndConst *value) {
  self->BitAndConst = *value;
}

//  reads the data member instr_BitOrConst QV4::Moth::Instr::BitOrConst
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_BitOrConst *ritual_get_3QV44Moth5Instr10BitOrConst(
    QV4::Moth::Instr *self) {
  return &self->BitOrConst;
}

//  writes the data member instr_BitOrConst QV4::Moth::Instr::BitOrConst
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr10BitOrConst(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_BitOrConst *value) {
  self->BitOrConst = *value;
}

//  reads the data member instr_BitXorConst QV4::Moth::Instr::BitXorConst
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_BitXorConst *ritual_get_3QV44Moth5Instr11BitXorConst(
    QV4::Moth::Instr *self) {
  return &self->BitXorConst;
}

//  writes the data member instr_BitXorConst QV4::Moth::Instr::BitXorConst
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr11BitXorConst(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_BitXorConst *value) {
  self->BitXorConst = *value;
}

//  reads the data member instr_UShrConst QV4::Moth::Instr::UShrConst
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_UShrConst *ritual_get_3QV44Moth5Instr9UShrConst(
    QV4::Moth::Instr *self) {
  return &self->UShrConst;
}

//  writes the data member instr_UShrConst QV4::Moth::Instr::UShrConst
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr9UShrConst(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_UShrConst *value) {
  self->UShrConst = *value;
}

//  reads the data member instr_ShrConst QV4::Moth::Instr::ShrConst
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_ShrConst *ritual_get_3QV44Moth5Instr8ShrConst(
    QV4::Moth::Instr *self) {
  return &self->ShrConst;
}

//  writes the data member instr_ShrConst QV4::Moth::Instr::ShrConst
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr8ShrConst(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_ShrConst *value) {
  self->ShrConst = *value;
}

//  reads the data member instr_ShlConst QV4::Moth::Instr::ShlConst
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_ShlConst *ritual_get_3QV44Moth5Instr8ShlConst(
    QV4::Moth::Instr *self) {
  return &self->ShlConst;
}

//  writes the data member instr_ShlConst QV4::Moth::Instr::ShlConst
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr8ShlConst(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_ShlConst *value) {
  self->ShlConst = *value;
}

//  reads the data member instr_Exp QV4::Moth::Instr::Exp
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Exp *ritual_get_3QV44Moth5Instr3Exp(
    QV4::Moth::Instr *self) {
  return &self->Exp;
}

//  writes the data member instr_Exp QV4::Moth::Instr::Exp
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr3Exp(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Exp *value) {
  self->Exp = *value;
}

//  reads the data member instr_Mul QV4::Moth::Instr::Mul
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Mul *ritual_get_3QV44Moth5Instr3Mul(
    QV4::Moth::Instr *self) {
  return &self->Mul;
}

//  writes the data member instr_Mul QV4::Moth::Instr::Mul
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr3Mul(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Mul *value) {
  self->Mul = *value;
}

//  reads the data member instr_Div QV4::Moth::Instr::Div
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Div *ritual_get_3QV44Moth5Instr3Div(
    QV4::Moth::Instr *self) {
  return &self->Div;
}

//  writes the data member instr_Div QV4::Moth::Instr::Div
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr3Div(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Div *value) {
  self->Div = *value;
}

//  reads the data member instr_Mod QV4::Moth::Instr::Mod
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Mod *ritual_get_3QV44Moth5Instr3Mod(
    QV4::Moth::Instr *self) {
  return &self->Mod;
}

//  writes the data member instr_Mod QV4::Moth::Instr::Mod
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr3Mod(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Mod *value) {
  self->Mod = *value;
}

//  reads the data member instr_Sub QV4::Moth::Instr::Sub
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Sub *ritual_get_3QV44Moth5Instr3Sub(
    QV4::Moth::Instr *self) {
  return &self->Sub;
}

//  writes the data member instr_Sub QV4::Moth::Instr::Sub
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr3Sub(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Sub *value) {
  self->Sub = *value;
}

//  reads the data member instr_As QV4::Moth::Instr::As
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_As *ritual_get_3QV44Moth5Instr2As(
    QV4::Moth::Instr *self) {
  return &self->As;
}

//  writes the data member instr_As QV4::Moth::Instr::As
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr2As(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_As *value) {
  self->As = *value;
}

//  reads the data member instr_CallValue QV4::Moth::Instr::CallValue
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CallValue *ritual_get_3QV44Moth5Instr9CallValue(
    QV4::Moth::Instr *self) {
  return &self->CallValue;
}

//  writes the data member instr_CallValue QV4::Moth::Instr::CallValue
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr9CallValue(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CallValue *value) {
  self->CallValue = *value;
}

//  reads the data member instr_CallWithReceiver
//      QV4::Moth::Instr::CallWithReceiver
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CallWithReceiver *ritual_get_3QV44Moth5Instr16CallWithReceiver(
    QV4::Moth::Instr *self) {
  return &self->CallWithReceiver;
}

//  writes the data member instr_CallWithReceiver
//      QV4::Moth::Instr::CallWithReceiver
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr16CallWithReceiver(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CallWithReceiver *value) {
  self->CallWithReceiver = *value;
}

//  reads the data member instr_CallProperty QV4::Moth::Instr::CallProperty
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CallProperty *ritual_get_3QV44Moth5Instr12CallProperty(
    QV4::Moth::Instr *self) {
  return &self->CallProperty;
}

//  writes the data member instr_CallProperty QV4::Moth::Instr::CallProperty
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr12CallProperty(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CallProperty *value) {
  self->CallProperty = *value;
}

//  reads the data member instr_CallPropertyLookup
//      QV4::Moth::Instr::CallPropertyLookup
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CallPropertyLookup *ritual_get_3QV44Moth5Instr18CallPropertyLookup(
    QV4::Moth::Instr *self) {
  return &self->CallPropertyLookup;
}

//  writes the data member instr_CallPropertyLookup
//      QV4::Moth::Instr::CallPropertyLookup
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr18CallPropertyLookup(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CallPropertyLookup *value) {
  self->CallPropertyLookup = *value;
}

//  reads the data member instr_CallName QV4::Moth::Instr::CallName
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CallName *ritual_get_3QV44Moth5Instr8CallName(
    QV4::Moth::Instr *self) {
  return &self->CallName;
}

//  writes the data member instr_CallName QV4::Moth::Instr::CallName
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr8CallName(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CallName *value) {
  self->CallName = *value;
}

//  reads the data member instr_CallPossiblyDirectEval
//      QV4::Moth::Instr::CallPossiblyDirectEval
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CallPossiblyDirectEval *ritual_get_3QV44Moth5Instr22CallPossiblyDirectEval(
    QV4::Moth::Instr *self) {
  return &self->CallPossiblyDirectEval;
}

//  writes the data member instr_CallPossiblyDirectEval
//      QV4::Moth::Instr::CallPossiblyDirectEval
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr22CallPossiblyDirectEval(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CallPossiblyDirectEval *value) {
  self->CallPossiblyDirectEval = *value;
}

//  reads the data member instr_CallGlobalLookup
//      QV4::Moth::Instr::CallGlobalLookup
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CallGlobalLookup *ritual_get_3QV44Moth5Instr16CallGlobalLookup(
    QV4::Moth::Instr *self) {
  return &self->CallGlobalLookup;
}

//  writes the data member instr_CallGlobalLookup
//      QV4::Moth::Instr::CallGlobalLookup
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr16CallGlobalLookup(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CallGlobalLookup *value) {
  self->CallGlobalLookup = *value;
}

//  reads the data member instr_CallQmlContextPropertyLookup
//      QV4::Moth::Instr::CallQmlContextPropertyLookup
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CallQmlContextPropertyLookup *ritual_get_3QV44Moth5Instr28CallQmlContextPropertyLookup(
    QV4::Moth::Instr *self) {
  return &self->CallQmlContextPropertyLookup;
}

//  writes the data member instr_CallQmlContextPropertyLookup
//      QV4::Moth::Instr::CallQmlContextPropertyLookup
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr28CallQmlContextPropertyLookup(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CallQmlContextPropertyLookup *value) {
  self->CallQmlContextPropertyLookup = *value;
}

//  reads the data member instr_CallWithSpread
//      QV4::Moth::Instr::CallWithSpread
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CallWithSpread *ritual_get_3QV44Moth5Instr14CallWithSpread(
    QV4::Moth::Instr *self) {
  return &self->CallWithSpread;
}

//  writes the data member instr_CallWithSpread
//      QV4::Moth::Instr::CallWithSpread
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr14CallWithSpread(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CallWithSpread *value) {
  self->CallWithSpread = *value;
}

//  reads the data member instr_Construct QV4::Moth::Instr::Construct
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Construct *ritual_get_3QV44Moth5Instr9Construct(
    QV4::Moth::Instr *self) {
  return &self->Construct;
}

//  writes the data member instr_Construct QV4::Moth::Instr::Construct
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr9Construct(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Construct *value) {
  self->Construct = *value;
}

//  reads the data member instr_ConstructWithSpread
//      QV4::Moth::Instr::ConstructWithSpread
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_ConstructWithSpread *ritual_get_3QV44Moth5Instr19ConstructWithSpread(
    QV4::Moth::Instr *self) {
  return &self->ConstructWithSpread;
}

//  writes the data member instr_ConstructWithSpread
//      QV4::Moth::Instr::ConstructWithSpread
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr19ConstructWithSpread(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_ConstructWithSpread *value) {
  self->ConstructWithSpread = *value;
}

//  reads the data member instr_SetUnwindHandler
//      QV4::Moth::Instr::SetUnwindHandler
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_SetUnwindHandler *ritual_get_3QV44Moth5Instr16SetUnwindHandler(
    QV4::Moth::Instr *self) {
  return &self->SetUnwindHandler;
}

//  writes the data member instr_SetUnwindHandler
//      QV4::Moth::Instr::SetUnwindHandler
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr16SetUnwindHandler(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_SetUnwindHandler *value) {
  self->SetUnwindHandler = *value;
}

//  reads the data member instr_UnwindDispatch
//      QV4::Moth::Instr::UnwindDispatch
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_UnwindDispatch *ritual_get_3QV44Moth5Instr14UnwindDispatch(
    QV4::Moth::Instr *self) {
  return &self->UnwindDispatch;
}

//  writes the data member instr_UnwindDispatch
//      QV4::Moth::Instr::UnwindDispatch
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr14UnwindDispatch(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_UnwindDispatch *value) {
  self->UnwindDispatch = *value;
}

//  reads the data member instr_UnwindToLabel QV4::Moth::Instr::UnwindToLabel
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_UnwindToLabel *ritual_get_3QV44Moth5Instr13UnwindToLabel(
    QV4::Moth::Instr *self) {
  return &self->UnwindToLabel;
}

//  writes the data member instr_UnwindToLabel
//      QV4::Moth::Instr::UnwindToLabel
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr13UnwindToLabel(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_UnwindToLabel *value) {
  self->UnwindToLabel = *value;
}

//  reads the data member instr_DeadTemporalZoneCheck
//      QV4::Moth::Instr::DeadTemporalZoneCheck
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_DeadTemporalZoneCheck *ritual_get_3QV44Moth5Instr21DeadTemporalZoneCheck(
    QV4::Moth::Instr *self) {
  return &self->DeadTemporalZoneCheck;
}

//  writes the data member instr_DeadTemporalZoneCheck
//      QV4::Moth::Instr::DeadTemporalZoneCheck
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr21DeadTemporalZoneCheck(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_DeadTemporalZoneCheck *value) {
  self->DeadTemporalZoneCheck = *value;
}

//  reads the data member instr_ThrowException
//      QV4::Moth::Instr::ThrowException
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_ThrowException *ritual_get_3QV44Moth5Instr14ThrowException(
    QV4::Moth::Instr *self) {
  return &self->ThrowException;
}

//  writes the data member instr_ThrowException
//      QV4::Moth::Instr::ThrowException
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr14ThrowException(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_ThrowException *value) {
  self->ThrowException = *value;
}

//  reads the data member instr_GetException QV4::Moth::Instr::GetException
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_GetException *ritual_get_3QV44Moth5Instr12GetException(
    QV4::Moth::Instr *self) {
  return &self->GetException;
}

//  writes the data member instr_GetException QV4::Moth::Instr::GetException
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr12GetException(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_GetException *value) {
  self->GetException = *value;
}

//  reads the data member instr_SetException QV4::Moth::Instr::SetException
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_SetException *ritual_get_3QV44Moth5Instr12SetException(
    QV4::Moth::Instr *self) {
  return &self->SetException;
}

//  writes the data member instr_SetException QV4::Moth::Instr::SetException
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr12SetException(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_SetException *value) {
  self->SetException = *value;
}

//  reads the data member instr_CreateCallContext
//      QV4::Moth::Instr::CreateCallContext
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CreateCallContext *ritual_get_3QV44Moth5Instr17CreateCallContext(
    QV4::Moth::Instr *self) {
  return &self->CreateCallContext;
}

//  writes the data member instr_CreateCallContext
//      QV4::Moth::Instr::CreateCallContext
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr17CreateCallContext(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CreateCallContext *value) {
  self->CreateCallContext = *value;
}

//  reads the data member instr_PushCatchContext
//      QV4::Moth::Instr::PushCatchContext
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_PushCatchContext *ritual_get_3QV44Moth5Instr16PushCatchContext(
    QV4::Moth::Instr *self) {
  return &self->PushCatchContext;
}

//  writes the data member instr_PushCatchContext
//      QV4::Moth::Instr::PushCatchContext
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr16PushCatchContext(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_PushCatchContext *value) {
  self->PushCatchContext = *value;
}

//  reads the data member instr_PushWithContext
//      QV4::Moth::Instr::PushWithContext
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_PushWithContext *ritual_get_3QV44Moth5Instr15PushWithContext(
    QV4::Moth::Instr *self) {
  return &self->PushWithContext;
}

//  writes the data member instr_PushWithContext
//      QV4::Moth::Instr::PushWithContext
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr15PushWithContext(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_PushWithContext *value) {
  self->PushWithContext = *value;
}

//  reads the data member instr_PushBlockContext
//      QV4::Moth::Instr::PushBlockContext
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_PushBlockContext *ritual_get_3QV44Moth5Instr16PushBlockContext(
    QV4::Moth::Instr *self) {
  return &self->PushBlockContext;
}

//  writes the data member instr_PushBlockContext
//      QV4::Moth::Instr::PushBlockContext
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr16PushBlockContext(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_PushBlockContext *value) {
  self->PushBlockContext = *value;
}

//  reads the data member instr_CloneBlockContext
//      QV4::Moth::Instr::CloneBlockContext
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CloneBlockContext *ritual_get_3QV44Moth5Instr17CloneBlockContext(
    QV4::Moth::Instr *self) {
  return &self->CloneBlockContext;
}

//  writes the data member instr_CloneBlockContext
//      QV4::Moth::Instr::CloneBlockContext
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr17CloneBlockContext(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CloneBlockContext *value) {
  self->CloneBlockContext = *value;
}

//  reads the data member instr_PopContext QV4::Moth::Instr::PopContext
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_PopContext *ritual_get_3QV44Moth5Instr10PopContext(
    QV4::Moth::Instr *self) {
  return &self->PopContext;
}

//  writes the data member instr_PopContext QV4::Moth::Instr::PopContext
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr10PopContext(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_PopContext *value) {
  self->PopContext = *value;
}

//  reads the data member instr_GetIterator QV4::Moth::Instr::GetIterator
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_GetIterator *ritual_get_3QV44Moth5Instr11GetIterator(
    QV4::Moth::Instr *self) {
  return &self->GetIterator;
}

//  writes the data member instr_GetIterator QV4::Moth::Instr::GetIterator
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr11GetIterator(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_GetIterator *value) {
  self->GetIterator = *value;
}

//  reads the data member instr_IteratorNext QV4::Moth::Instr::IteratorNext
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_IteratorNext *ritual_get_3QV44Moth5Instr12IteratorNext(
    QV4::Moth::Instr *self) {
  return &self->IteratorNext;
}

//  writes the data member instr_IteratorNext QV4::Moth::Instr::IteratorNext
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr12IteratorNext(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_IteratorNext *value) {
  self->IteratorNext = *value;
}

//  reads the data member instr_IteratorClose QV4::Moth::Instr::IteratorClose
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_IteratorClose *ritual_get_3QV44Moth5Instr13IteratorClose(
    QV4::Moth::Instr *self) {
  return &self->IteratorClose;
}

//  writes the data member instr_IteratorClose
//      QV4::Moth::Instr::IteratorClose
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr13IteratorClose(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_IteratorClose *value) {
  self->IteratorClose = *value;
}

//  reads the data member instr_DestructureRestElement
//      QV4::Moth::Instr::DestructureRestElement
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_DestructureRestElement *ritual_get_3QV44Moth5Instr22DestructureRestElement(
    QV4::Moth::Instr *self) {
  return &self->DestructureRestElement;
}

//  writes the data member instr_DestructureRestElement
//      QV4::Moth::Instr::DestructureRestElement
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr22DestructureRestElement(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_DestructureRestElement *value) {
  self->DestructureRestElement = *value;
}

//  reads the data member instr_DeleteProperty
//      QV4::Moth::Instr::DeleteProperty
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_DeleteProperty *ritual_get_3QV44Moth5Instr14DeleteProperty(
    QV4::Moth::Instr *self) {
  return &self->DeleteProperty;
}

//  writes the data member instr_DeleteProperty
//      QV4::Moth::Instr::DeleteProperty
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr14DeleteProperty(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_DeleteProperty *value) {
  self->DeleteProperty = *value;
}

//  reads the data member instr_DeleteName QV4::Moth::Instr::DeleteName
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_DeleteName *ritual_get_3QV44Moth5Instr10DeleteName(
    QV4::Moth::Instr *self) {
  return &self->DeleteName;
}

//  writes the data member instr_DeleteName QV4::Moth::Instr::DeleteName
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr10DeleteName(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_DeleteName *value) {
  self->DeleteName = *value;
}

//  reads the data member instr_TypeofName QV4::Moth::Instr::TypeofName
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_TypeofName *ritual_get_3QV44Moth5Instr10TypeofName(
    QV4::Moth::Instr *self) {
  return &self->TypeofName;
}

//  writes the data member instr_TypeofName QV4::Moth::Instr::TypeofName
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr10TypeofName(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_TypeofName *value) {
  self->TypeofName = *value;
}

//  reads the data member instr_TypeofValue QV4::Moth::Instr::TypeofValue
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_TypeofValue *ritual_get_3QV44Moth5Instr11TypeofValue(
    QV4::Moth::Instr *self) {
  return &self->TypeofValue;
}

//  writes the data member instr_TypeofValue QV4::Moth::Instr::TypeofValue
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr11TypeofValue(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_TypeofValue *value) {
  self->TypeofValue = *value;
}

//  reads the data member instr_DeclareVar QV4::Moth::Instr::DeclareVar
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_DeclareVar *ritual_get_3QV44Moth5Instr10DeclareVar(
    QV4::Moth::Instr *self) {
  return &self->DeclareVar;
}

//  writes the data member instr_DeclareVar QV4::Moth::Instr::DeclareVar
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr10DeclareVar(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_DeclareVar *value) {
  self->DeclareVar = *value;
}

//  reads the data member instr_DefineArray QV4::Moth::Instr::DefineArray
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_DefineArray *ritual_get_3QV44Moth5Instr11DefineArray(
    QV4::Moth::Instr *self) {
  return &self->DefineArray;
}

//  writes the data member instr_DefineArray QV4::Moth::Instr::DefineArray
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr11DefineArray(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_DefineArray *value) {
  self->DefineArray = *value;
}

//  reads the data member instr_DefineObjectLiteral
//      QV4::Moth::Instr::DefineObjectLiteral
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_DefineObjectLiteral *ritual_get_3QV44Moth5Instr19DefineObjectLiteral(
    QV4::Moth::Instr *self) {
  return &self->DefineObjectLiteral;
}

//  writes the data member instr_DefineObjectLiteral
//      QV4::Moth::Instr::DefineObjectLiteral
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr19DefineObjectLiteral(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_DefineObjectLiteral *value) {
  self->DefineObjectLiteral = *value;
}

//  reads the data member instr_CreateMappedArgumentsObject
//      QV4::Moth::Instr::CreateMappedArgumentsObject
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CreateMappedArgumentsObject *ritual_get_3QV44Moth5Instr27CreateMappedArgumentsObject(
    QV4::Moth::Instr *self) {
  return &self->CreateMappedArgumentsObject;
}

//  writes the data member instr_CreateMappedArgumentsObject
//      QV4::Moth::Instr::CreateMappedArgumentsObject
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr27CreateMappedArgumentsObject(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CreateMappedArgumentsObject *value) {
  self->CreateMappedArgumentsObject = *value;
}

//  reads the data member instr_CreateUnmappedArgumentsObject
//      QV4::Moth::Instr::CreateUnmappedArgumentsObject
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CreateUnmappedArgumentsObject *ritual_get_3QV44Moth5Instr29CreateUnmappedArgumentsObject(
    QV4::Moth::Instr *self) {
  return &self->CreateUnmappedArgumentsObject;
}

//  writes the data member instr_CreateUnmappedArgumentsObject
//      QV4::Moth::Instr::CreateUnmappedArgumentsObject
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr29CreateUnmappedArgumentsObject(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CreateUnmappedArgumentsObject *value) {
  self->CreateUnmappedArgumentsObject = *value;
}

//  reads the data member instr_CreateRestParameter
//      QV4::Moth::Instr::CreateRestParameter
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CreateRestParameter *ritual_get_3QV44Moth5Instr19CreateRestParameter(
    QV4::Moth::Instr *self) {
  return &self->CreateRestParameter;
}

//  writes the data member instr_CreateRestParameter
//      QV4::Moth::Instr::CreateRestParameter
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr19CreateRestParameter(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CreateRestParameter *value) {
  self->CreateRestParameter = *value;
}

//  reads the data member instr_Yield QV4::Moth::Instr::Yield
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Yield *ritual_get_3QV44Moth5Instr5Yield(
    QV4::Moth::Instr *self) {
  return &self->Yield;
}

//  writes the data member instr_Yield QV4::Moth::Instr::Yield
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr5Yield(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Yield *value) {
  self->Yield = *value;
}

//  reads the data member instr_YieldStar QV4::Moth::Instr::YieldStar
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_YieldStar *ritual_get_3QV44Moth5Instr9YieldStar(
    QV4::Moth::Instr *self) {
  return &self->YieldStar;
}

//  writes the data member instr_YieldStar QV4::Moth::Instr::YieldStar
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr9YieldStar(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_YieldStar *value) {
  self->YieldStar = *value;
}

//  reads the data member instr_Resume QV4::Moth::Instr::Resume
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Resume *ritual_get_3QV44Moth5Instr6Resume(
    QV4::Moth::Instr *self) {
  return &self->Resume;
}

//  writes the data member instr_Resume QV4::Moth::Instr::Resume
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr6Resume(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Resume *value) {
  self->Resume = *value;
}

//  reads the data member instr_IteratorNextForYieldStar
//      QV4::Moth::Instr::IteratorNextForYieldStar
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_IteratorNextForYieldStar *ritual_get_3QV44Moth5Instr24IteratorNextForYieldStar(
    QV4::Moth::Instr *self) {
  return &self->IteratorNextForYieldStar;
}

//  writes the data member instr_IteratorNextForYieldStar
//      QV4::Moth::Instr::IteratorNextForYieldStar
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr24IteratorNextForYieldStar(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_IteratorNextForYieldStar *value) {
  self->IteratorNextForYieldStar = *value;
}

//  reads the data member instr_CreateClass QV4::Moth::Instr::CreateClass
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_CreateClass *ritual_get_3QV44Moth5Instr11CreateClass(
    QV4::Moth::Instr *self) {
  return &self->CreateClass;
}

//  writes the data member instr_CreateClass QV4::Moth::Instr::CreateClass
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr11CreateClass(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_CreateClass *value) {
  self->CreateClass = *value;
}

//  reads the data member instr_LoadSuperConstructor
//      QV4::Moth::Instr::LoadSuperConstructor
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_LoadSuperConstructor *ritual_get_3QV44Moth5Instr20LoadSuperConstructor(
    QV4::Moth::Instr *self) {
  return &self->LoadSuperConstructor;
}

//  writes the data member instr_LoadSuperConstructor
//      QV4::Moth::Instr::LoadSuperConstructor
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr20LoadSuperConstructor(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_LoadSuperConstructor *value) {
  self->LoadSuperConstructor = *value;
}

//  reads the data member instr_PushScriptContext
//      QV4::Moth::Instr::PushScriptContext
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_PushScriptContext *ritual_get_3QV44Moth5Instr17PushScriptContext(
    QV4::Moth::Instr *self) {
  return &self->PushScriptContext;
}

//  writes the data member instr_PushScriptContext
//      QV4::Moth::Instr::PushScriptContext
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr17PushScriptContext(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_PushScriptContext *value) {
  self->PushScriptContext = *value;
}

//  reads the data member instr_PopScriptContext
//      QV4::Moth::Instr::PopScriptContext
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_PopScriptContext *ritual_get_3QV44Moth5Instr16PopScriptContext(
    QV4::Moth::Instr *self) {
  return &self->PopScriptContext;
}

//  writes the data member instr_PopScriptContext
//      QV4::Moth::Instr::PopScriptContext
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr16PopScriptContext(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_PopScriptContext *value) {
  self->PopScriptContext = *value;
}

//  reads the data member instr_InitializeBlockDeadTemporalZone
//      QV4::Moth::Instr::InitializeBlockDeadTemporalZone
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_InitializeBlockDeadTemporalZone *ritual_get_3QV44Moth5Instr31InitializeBlockDeadTemporalZone(
    QV4::Moth::Instr *self) {
  return &self->InitializeBlockDeadTemporalZone;
}

//  writes the data member instr_InitializeBlockDeadTemporalZone
//      QV4::Moth::Instr::InitializeBlockDeadTemporalZone
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr31InitializeBlockDeadTemporalZone(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_InitializeBlockDeadTemporalZone *value) {
  self->InitializeBlockDeadTemporalZone = *value;
}

//  reads the data member instr_ThrowOnNullOrUndefined
//      QV4::Moth::Instr::ThrowOnNullOrUndefined
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_ThrowOnNullOrUndefined *ritual_get_3QV44Moth5Instr22ThrowOnNullOrUndefined(
    QV4::Moth::Instr *self) {
  return &self->ThrowOnNullOrUndefined;
}

//  writes the data member instr_ThrowOnNullOrUndefined
//      QV4::Moth::Instr::ThrowOnNullOrUndefined
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr22ThrowOnNullOrUndefined(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_ThrowOnNullOrUndefined *value) {
  self->ThrowOnNullOrUndefined = *value;
}

//  reads the data member instr_GetTemplateObject
//      QV4::Moth::Instr::GetTemplateObject
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_GetTemplateObject *ritual_get_3QV44Moth5Instr17GetTemplateObject(
    QV4::Moth::Instr *self) {
  return &self->GetTemplateObject;
}

//  writes the data member instr_GetTemplateObject
//      QV4::Moth::Instr::GetTemplateObject
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr17GetTemplateObject(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_GetTemplateObject *value) {
  self->GetTemplateObject = *value;
}

//  reads the data member instr_TailCall QV4::Moth::Instr::TailCall
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_TailCall *ritual_get_3QV44Moth5Instr8TailCall(
    QV4::Moth::Instr *self) {
  return &self->TailCall;
}

//  writes the data member instr_TailCall QV4::Moth::Instr::TailCall
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr8TailCall(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_TailCall *value) {
  self->TailCall = *value;
}

//  reads the data member instr_Debug QV4::Moth::Instr::Debug
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::instr_Debug *ritual_get_3QV44Moth5Instr5Debug(
    QV4::Moth::Instr *self) {
  return &self->Debug;
}

//  writes the data member instr_Debug QV4::Moth::Instr::Debug
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth5Instr5Debug(
    QV4::Moth::Instr *self,
    const QV4::Moth::Instr::instr_Debug *value) {
  self->Debug = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::Instr, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_Instr() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::Instr>());
}
