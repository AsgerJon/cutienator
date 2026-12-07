//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4memberdata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4memberdata_p.h>
#include <QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4memberdata_p.h>
#include <QtQml/private/qv4mm_p.h>
#include <QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/jsruntime/qv4memberdata.cpp, line 13, as local:qv4memberdata.cpp:nextPowerOfTwo
static size_t nextPowerOfTwo(size_t s)
{
    --s;
    s |= s >> 1;
    s |= s >> 2;
    s |= s >> 4;
    s |= s >> 8;
    s |= s >> 16;
#if (QT_POINTER_SIZE == 8)
        s |= s >> 32;
#endif
    ++s;
    return s;
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4memberdata.cpp, line 28, as _ZN3QV410MemberData8allocateEPNS_15ExecutionEngineEjPNS_4Heap10MemberDataE
namespace QV4 {
inline Heap::MemberData *MemberData::allocate(ExecutionEngine *e, uint n, Heap::MemberData *old)
{
    Q_ASSERT(!old || old->values.size <= n);
    if (!n)
        n = 4;

    size_t alloc = MemoryManager::align(sizeof(Heap::MemberData) + (n - 1)*sizeof(Value));
    // round up to next power of two to avoid quadratic behaviour for very large objects
    alloc = nextPowerOfTwo(alloc);

    // The above code can overflow in a number of interesting ways. All of those are unsigned,
    // and therefore defined behavior. Still, apply some sane bounds.
    const size_t intMax = std::numeric_limits<int>::max();
    if (alloc > intMax)
        alloc = intMax;

    Heap::MemberData *m;
    if (old) {
        const size_t oldSize = sizeof(Heap::MemberData) + (old->values.size - 1) * sizeof(Value);
        if (oldSize > alloc)
            alloc = oldSize;
        m = e->memoryManager->allocManaged<MemberData>(alloc);
        // no write barrier required here, as m gets marked later when member data is set
        memcpy(m, old, oldSize);
    } else {
        m = e->memoryManager->allocManaged<MemberData>(alloc);
        m->init();
    }

    m->values.alloc = static_cast<uint>((alloc - sizeof(Heap::MemberData) + sizeof(Value))/sizeof(Value));
    m->values.size = m->values.alloc;
    return m;
}
}  // namespace QV4
//  -----------------------------------------------------------------------

//  void QV4::MemberData::__dataTest()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV410MemberData10__dataTestEv(QV4::MemberData *self) {
  self->__dataTest();
}

//  QV4::Heap::MemberData *QV4::MemberData::d_unchecked() const
extern "C" Q_DECL_EXPORT
QV4::Heap::MemberData *ritual_ZNK3QV410MemberData11d_uncheckedEv(
    const QV4::MemberData *self) {
  return self->d_unchecked();
}

//  QV4::Heap::MemberData *QV4::MemberData::d() const
extern "C" Q_DECL_EXPORT
QV4::Heap::MemberData *ritual_ZNK3QV410MemberData1dEv(
    const QV4::MemberData *self) {
  return self->d();
}

//  Heap::InternalClass
//      *QV4::MemberData::defaultInternalClass(QV4::EngineBase *e)
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass *ritual_ZN3QV410MemberData20defaultInternalClassEPNS_10EngineBaseE(
    QV4::EngineBase *e) {
  return QV4::MemberData::defaultInternalClass(e);
}

//  const Value &QV4::MemberData::operator[](uint idx) const
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_ZNK3QV410MemberDataixEj(
    const QV4::MemberData *self,
    uint idx) {
  return new QV4::Value(self->operator[](idx));
}

//  const Value *QV4::MemberData::data() const
extern "C" Q_DECL_EXPORT
const QV4::Value *ritual_ZNK3QV410MemberData4dataEv(
    const QV4::MemberData *self) {
  return self->data();
}

//  void QV4::MemberData::set(EngineBase *e, uint index, Value v)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV410MemberData3setEPNS_10EngineBaseEjNS_5ValueE(
    QV4::MemberData *self,
    QV4::EngineBase *e,
    uint index,
    const QV4::Value *v) {
  self->set(e, index, *v);
}

//  void QV4::MemberData::set(EngineBase *e, uint index, Heap::Base *b)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV410MemberData3setEPNS_10EngineBaseEjPNS_4Heap4BaseE(
    QV4::MemberData *self,
    QV4::EngineBase *e,
    uint index,
    QV4::Heap::Base *b) {
  self->set(e, index, b);
}

//  uint QV4::MemberData::size() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK3QV410MemberData4sizeEv(const QV4::MemberData *self) {
  return self->size();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Heap::MemberData *QV4::MemberData::allocate(QV4::ExecutionEngine *e, uint
//      n, Heap::MemberData *old)
extern "C" Q_DECL_EXPORT
QV4::Heap::MemberData *ritual_ZN3QV410MemberData8allocateEPNS_15ExecutionEngineEjPNS_4Heap10MemberDataE(
    QV4::ExecutionEngine *e,
    uint n,
    QV4::Heap::MemberData *old) {
  return QV4::MemberData::allocate(e, n, old);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::MemberData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_MemberData() {
  return new QMetaType(QMetaType::fromType<QV4::MemberData>());
}
