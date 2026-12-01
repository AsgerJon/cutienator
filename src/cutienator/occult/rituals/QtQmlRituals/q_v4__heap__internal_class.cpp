//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4internalclass_p.h, Qt 6.12.0. Edited by
//  hand on 2026-11-30 (the hand fix): the rituals the cute class calls that
//  this file lacked are added at its end, under the heading of that day:
//  written by dev_tooling.RitualGenerator, with its probe compiled as the
//  summon compiles the file, which its probe of every part at once refused.
//  Kept as it is when the generator runs again.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4internalclass_p.h>
#include <QtQml/6.12.0/QtQml/private/qv4propertykey_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4internalclass_p.h>
#include <QtQml/private/qv4string_p.h>
#include <QtQml/private/qv4engine_p.h>
#include <QtQml/private/qv4identifierhash_p.h>
#include <QtQml/private/qv4object_p.h>
#include <QtQml/private/qv4value_p.h>
#include <QtQml/private/qv4mm_p.h>
#include <QtQml/private/qprimefornumbits_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/jsruntime/qv4internalclass.cpp, line 324, as local:qv4internalclass.cpp:addDummyEntry
namespace QV4::Heap {
static void addDummyEntry(InternalClass *newClass, PropertyHash::Entry e)
{
    // add a dummy entry, since we need two entries for accessors
    newClass->propertyTable.addEntry(e, newClass->size);
    newClass->nameMap.add(newClass->size, PropertyKey::invalid());
    newClass->propertyData.add(newClass->size, PropertyAttributes());
    ++newClass->size;
}
}  // namespace QV4::Heap

//  from ../qtdeclarative/src/qml/jsruntime/qv4internalclass.cpp, line 333, as local:qv4internalclass.cpp:attributesFromFlags
namespace QV4::Heap {
static PropertyAttributes attributesFromFlags(int flags)
{
    PropertyAttributes attributes;
    attributes.m_all = uchar(flags);
    return attributes;
}
}  // namespace QV4::Heap

//  from ../qtdeclarative/src/qml/jsruntime/qv4internalclass.cpp, line 340, as local:qv4internalclass.cpp:cleanInternalClass
namespace QV4::Heap {
static Heap::InternalClass *cleanInternalClass(Heap::InternalClass *orig)
{
    if (++orig->numRedundantTransitions < Heap::InternalClass::MaxRedundantTransitions)
        return orig;

    // We will generally add quite a few transitions here. We have 255 redundant ones.
    // We can expect at least as many significant ones in addition.
    QVarLengthArray<InternalClassTransition, 1> transitions;

    Scope scope(orig->engine);
    Scoped<QV4::InternalClass> child(scope, orig);

    {
        quint8 remainingRedundantTransitions = orig->numRedundantTransitions;
        QSet<PropertyKey> properties;
        int structureChanges = 0;

        Scoped<QV4::InternalClass> parent(scope, orig->parent);
        while (parent && remainingRedundantTransitions > 0) {
            Q_ASSERT(child->d() != scope.engine->classes[ExecutionEngine::Class_Empty]);
            const auto it = std::find_if(
                        parent->d()->transitions.begin(), parent->d()->transitions.end(),
                        [&child](const InternalClassTransition &t) {
                return child->d() == t.lookup;
            });
            Q_ASSERT(it != parent->d()->transitions.end());

            if (it->flags & InternalClassTransition::StructureChange) {
                // A structural change. Each kind of structural change has to be recorded only once.
                if ((structureChanges & it->flags) != it->flags) {
                    transitions.push_back(*it);
                    structureChanges |= it->flags;
                } else {
                    --remainingRedundantTransitions;
                }
            } else if (!properties.contains(it->id)) {
                // We only need the final state of the property.
                properties.insert(it->id);

                // Property removal creates _two_ redundant transitions.
                // We don't have to replay either, but numRedundantTransitions only records one.
                if (it->flags != 0)
                    transitions.push_back(*it);
            } else {
                --remainingRedundantTransitions;
            }

            child = parent->d();
            parent = child->d()->parent;
            Q_ASSERT(child->d() != parent->d());
        }
    }

    for (auto it = transitions.rbegin(); it != transitions.rend(); ++it) {
        switch (it->flags) {
        case InternalClassTransition::NotExtensible:
            child = child->d()->nonExtensible();
            continue;
        case InternalClassTransition::VTableChange:
            child = child->d()->changeVTable(it->vtable);
            continue;
        case InternalClassTransition::PrototypeChange:
            child = child->d()->changePrototype(it->prototype);
            continue;
        case InternalClassTransition::ProtoClass:
            child = child->d()->asProtoClass();
            continue;
        case InternalClassTransition::Sealed:
            child = child->d()->sealed();
            continue;
        case InternalClassTransition::Frozen:
            child = child->d()->frozen();
            continue;
        case InternalClassTransition::Locked:
            child = child->d()->locked();
            continue;
        default:
            Q_ASSERT(it->flags != 0);
            Q_ASSERT(it->flags < InternalClassTransition::StructureChange);
            child = child->addMember(it->id, attributesFromFlags(it->flags));
            continue;
        }
    }

    return child->d();
}
}  // namespace QV4::Heap

//  from ../qtdeclarative/src/qml/jsruntime/qv4internalclass.cpp, line 28, as _ZN3QV412PropertyHash8addEntryERKNS0_5EntryEi
namespace QV4 {
inline void PropertyHash::addEntry(const PropertyHash::Entry &entry, int classSize)
{
    // fill up to max 50%
    bool grow = (d->alloc <= d->size*2);

    if (classSize < d->size || grow)
        detach(grow, classSize);

    uint idx = entry.identifier.id() % d->alloc;
    while (d->entries[idx].identifier.isValid()) {
        ++idx;
        idx %= d->alloc;
    }
    d->entries[idx] = entry;
    ++d->size;
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4internalclass.cpp, line 313, as _ZN3QV44Heap13InternalClass24lookupOrInsertTransitionERKNS_23InternalClassTransitionE
namespace QV4::Heap {
inline InternalClassTransition &InternalClass::lookupOrInsertTransition(const InternalClassTransition &t)
{
    QVarLengthArray<Transition, 1>::iterator it = std::lower_bound(transitions.begin(), transitions.end(), t);
    if (it != transitions.end() && *it == t) {
        return *it;
    } else {
        it = transitions.insert(it, t);
        return *it;
    }
}
}  // namespace QV4::Heap

//  from ../qtdeclarative/src/qml/jsruntime/qv4internalclass.cpp, line 246, as _ZN3QV44Heap13InternalClass4initEPS1_
namespace QV4::Heap {
inline void InternalClass::init(Heap::InternalClass *other)
{
    Base::init();
    new (&propertyTable) PropertyHash(other->propertyTable);
    new (&nameMap) SharedInternalClassData<PropertyKey>(other->nameMap);
    new (&propertyData) SharedInternalClassData<PropertyAttributes>(other->propertyData);
    new (&transitions) QVarLengthArray<Transition, 1>();

    engine = other->engine;
    vtable = other->vtable;
    prototype = other->prototype;
    parent = other;
    size = other->size;
    numRedundantTransitions = other->numRedundantTransitions;
    flags = other->flags;
    protoId = engine->newProtoId();

    internalClass.set(engine, other->internalClass);
    QV4::WriteBarrier::markCustom(engine, [&](QV4::MarkStack *stack) {
        if constexpr (QV4::WriteBarrier::isInsertionBarrier) {
            other->mark(stack);
        }
    });
}
}  // namespace QV4::Heap

//  from ../qtdeclarative/src/qml/jsruntime/qv4internalclass.cpp, line 539, as _ZN3QV44Heap13InternalClass13nonExtensibleEv
namespace QV4::Heap {
inline Heap::InternalClass *InternalClass::nonExtensible()
{
    if (!isExtensible())
        return this;

    Transition temp = { { PropertyKey::invalid() }, nullptr, Transition::NotExtensible};
    Transition &t = lookupOrInsertTransition(temp);
    if (t.lookup)
        return t.lookup;

    Scope scope(engine);
    Scoped<QV4::InternalClass> scopedNewClass(scope, engine->newClass(this));
    auto newClass = scopedNewClass->d();
    newClass->flags |= NotExtensible;

    t.lookup = newClass;
    Q_ASSERT(t.lookup);
    return newClass;
}
}  // namespace QV4::Heap

//  from ../qtdeclarative/src/qml/jsruntime/qv4internalclass.cpp, line 559, as _ZN3QV44Heap13InternalClass6lockedEv
namespace QV4::Heap {
inline InternalClass *InternalClass::locked()
{
    if (isLocked())
        return this;

    Transition temp = { { PropertyKey::invalid() }, nullptr, Transition::Locked};
    Transition &t = lookupOrInsertTransition(temp);
    if (t.lookup)
        return t.lookup;

    Scope scope(engine);
    Scoped<QV4::InternalClass> scopedNewClass(scope, engine->newClass(this));
    auto newClass = scopedNewClass->d();
    newClass->flags |= Locked;

    t.lookup = newClass;
    Q_ASSERT(t.lookup);
    return newClass;
}
}  // namespace QV4::Heap

//  from ../qtdeclarative/src/qml/jsruntime/qv4internalclass.cpp, line 742, as _ZNK3QV44Heap13InternalClass18isImplicitlyFrozenEv
namespace QV4::Heap {
inline bool InternalClass::isImplicitlyFrozen() const
{
    if (isFrozen())
        return true;

    for (uint i = 0; i < size; ++i) {
        const PropertyAttributes attrs = propertyData.at(i);
        if (attrs.isEmpty())
            continue;
        if ((attrs.isData() && attrs.isWritable()) || attrs.isConfigurable())
            return false;
    }

    return true;
}
}  // namespace QV4::Heap

//  from ../qtdeclarative/src/qml/jsruntime/qv4internalclass.cpp, line 758, as _ZN3QV44Heap13InternalClass12asProtoClassEv
namespace QV4::Heap {
inline Heap::InternalClass *InternalClass::asProtoClass()
{
    if (isUsedAsProto())
        return this;

    Transition temp = { { PropertyKey::invalid() }, nullptr, Transition::ProtoClass };
    Transition &t = lookupOrInsertTransition(temp);
    if (t.lookup)
        return t.lookup;

    Scope scope(engine);
    Scoped<QV4::InternalClass> scopedNewClass(scope, engine->newClass(this));
    auto newClass = scopedNewClass->d();
    newClass->flags |= UsedAsProto;

    t.lookup = newClass;
    Q_ASSERT(t.lookup);
    return newClass;
}
}  // namespace QV4::Heap

//  from ../qtdeclarative/src/qml/jsruntime/qv4internalclass.cpp, line 632, as _ZN3QV44Heap13InternalClass16removeChildEntryEPS1_
namespace QV4::Heap {
inline void InternalClass::removeChildEntry(InternalClass *child)
{
    Q_ASSERT(engine);
    for (auto &t : transitions) {
        if (t.lookup == child) {
            t.lookup = nullptr;
            return;
        }
    }
    Q_UNREACHABLE();

}
}  // namespace QV4::Heap
//  -----------------------------------------------------------------------

//  InternalClassTransition
//      &QV4::Heap::InternalClass::lookupOrInsertTransition(const
//      InternalClassTransition &t)
extern "C" Q_DECL_EXPORT
QV4::InternalClassTransition *ritual_ZN3QV44Heap13InternalClass24lookupOrInsertTransitionERKNS_23InternalClassTransitionE(
    QV4::Heap::InternalClass *self,
    const QV4::InternalClassTransition *t) {
  return &(self->lookupOrInsertTransition(*t));
}

//  bool QV4::Heap::InternalClass::isExtensible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV44Heap13InternalClass12isExtensibleEv(
    const QV4::Heap::InternalClass *self) {
  return self->isExtensible();
}

//  bool QV4::Heap::InternalClass::isSealed() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV44Heap13InternalClass8isSealedEv(
    const QV4::Heap::InternalClass *self) {
  return self->isSealed();
}

//  bool QV4::Heap::InternalClass::isFrozen() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV44Heap13InternalClass8isFrozenEv(
    const QV4::Heap::InternalClass *self) {
  return self->isFrozen();
}

//  bool QV4::Heap::InternalClass::isUsedAsProto() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV44Heap13InternalClass13isUsedAsProtoEv(
    const QV4::Heap::InternalClass *self) {
  return self->isUsedAsProto();
}

//  bool QV4::Heap::InternalClass::isLocked() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV44Heap13InternalClass8isLockedEv(
    const QV4::Heap::InternalClass *self) {
  return self->isLocked();
}

//  void QV4::Heap::InternalClass::init(InternalClass *other)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap13InternalClass4initEPS1_(
    QV4::Heap::InternalClass *self,
    QV4::Heap::InternalClass *other) {
  self->init(other);
}

//  ReturnedValue QV4::Heap::InternalClass::keyAt(uint index) const
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZNK3QV44Heap13InternalClass5keyAtEj(
    const QV4::Heap::InternalClass *self,
    uint index) {
  return self->keyAt(index);
}

//  InternalClass *QV4::Heap::InternalClass::nonExtensible()
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass *ritual_ZN3QV44Heap13InternalClass13nonExtensibleEv(
    QV4::Heap::InternalClass *self) {
  return self->nonExtensible();
}

//  InternalClass *QV4::Heap::InternalClass::locked()
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass *ritual_ZN3QV44Heap13InternalClass6lockedEv(
    QV4::Heap::InternalClass *self) {
  return self->locked();
}

//  PropertyHash::Entry *QV4::Heap::InternalClass::findEntry(const
//      PropertyKey id)
extern "C" Q_DECL_EXPORT
QV4::PropertyHash::Entry *ritual_ZN3QV44Heap13InternalClass9findEntryENS_11PropertyKeyE(
    QV4::Heap::InternalClass *self,
    const QV4::PropertyKey *id) {
  return self->findEntry(*id);
}

//  InternalClassEntry QV4::Heap::InternalClass::find(const PropertyKey id)
extern "C" Q_DECL_EXPORT
QV4::InternalClassEntry *ritual_ZN3QV44Heap13InternalClass4findENS_11PropertyKeyE(
    QV4::Heap::InternalClass *self,
    const QV4::PropertyKey *id) {
  return new QV4::InternalClassEntry(self->find(*id));
}

//  IndexAndAttribute QV4::Heap::InternalClass::findValueOrGetter(const
//      PropertyKey id)
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass::IndexAndAttribute *ritual_ZN3QV44Heap13InternalClass17findValueOrGetterENS_11PropertyKeyE(
    QV4::Heap::InternalClass *self,
    const QV4::PropertyKey *id) {
  return new QV4::Heap::InternalClass::IndexAndAttribute(
      self->findValueOrGetter(
          *id));
}

//  IndexAndAttribute QV4::Heap::InternalClass::findValueOrSetter(const
//      PropertyKey id)
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass::IndexAndAttribute *ritual_ZN3QV44Heap13InternalClass17findValueOrSetterENS_11PropertyKeyE(
    QV4::Heap::InternalClass *self,
    const QV4::PropertyKey *id) {
  return new QV4::Heap::InternalClass::IndexAndAttribute(
      self->findValueOrSetter(
          *id));
}

//  uint QV4::Heap::InternalClass::indexOfValueOrGetter(const PropertyKey id)
extern "C" Q_DECL_EXPORT
uint ritual_ZN3QV44Heap13InternalClass20indexOfValueOrGetterENS_11PropertyKeyE(
    QV4::Heap::InternalClass *self,
    const QV4::PropertyKey *id) {
  return self->indexOfValueOrGetter(*id);
}

//  bool QV4::Heap::InternalClass::verifyIndex(const PropertyKey id, uint
//      index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV44Heap13InternalClass11verifyIndexENS_11PropertyKeyEj(
    QV4::Heap::InternalClass *self,
    const QV4::PropertyKey *id,
    uint index) {
  return self->verifyIndex(*id, index);
}

//  bool QV4::Heap::InternalClass::isImplicitlyFrozen() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV44Heap13InternalClass18isImplicitlyFrozenEv(
    const QV4::Heap::InternalClass *self) {
  return self->isImplicitlyFrozen();
}

//  InternalClass *QV4::Heap::InternalClass::asProtoClass()
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass *ritual_ZN3QV44Heap13InternalClass12asProtoClassEv(
    QV4::Heap::InternalClass *self) {
  return self->asProtoClass();
}

//  InternalClass *QV4::Heap::InternalClass::changeVTable(const VTable *vt)
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass *ritual_ZN3QV44Heap13InternalClass12changeVTableEPKNS_6VTableE(
    QV4::Heap::InternalClass *self,
    const QV4::VTable *vt) {
  return self->changeVTable(vt);
}

//  InternalClass *QV4::Heap::InternalClass::changePrototype(Heap::Object
//      *proto)
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass *ritual_ZN3QV44Heap13InternalClass15changePrototypeEPNS0_6ObjectE(
    QV4::Heap::InternalClass *self,
    QV4::Heap::Object *proto) {
  return self->changePrototype(proto);
}

//  InternalClass *QV4::Heap::InternalClass::changeVTableImpl(const VTable
//      *vt)
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass *ritual_ZN3QV44Heap13InternalClass16changeVTableImplEPKNS_6VTableE(
    QV4::Heap::InternalClass *self,
    const QV4::VTable *vt) {
  return self->changeVTableImpl(vt);
}

//  InternalClass *QV4::Heap::InternalClass::changePrototypeImpl(Heap::Object
//      *proto)
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass *ritual_ZN3QV44Heap13InternalClass19changePrototypeImplEPNS0_6ObjectE(
    QV4::Heap::InternalClass *self,
    QV4::Heap::Object *proto) {
  return self->changePrototypeImpl(proto);
}

//  void QV4::Heap::InternalClass::removeChildEntry(InternalClass *child)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap13InternalClass16removeChildEntryEPS1_(
    QV4::Heap::InternalClass *self,
    QV4::Heap::InternalClass *child) {
  self->removeChildEntry(child);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member ExecutionEngine * QV4::Heap::InternalClass::engine
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_get_3QV44Heap13InternalClass6engine(
    QV4::Heap::InternalClass *self) {
  return self->engine;
}

//  writes the data member ExecutionEngine * QV4::Heap::InternalClass::engine
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap13InternalClass6engine(
    QV4::Heap::InternalClass *self,
    QV4::ExecutionEngine *value) {
  self->engine = value;
}

//  reads the data member const VTable * QV4::Heap::InternalClass::vtable
extern "C" Q_DECL_EXPORT
const QV4::VTable *ritual_get_3QV44Heap13InternalClass6vtable(
    QV4::Heap::InternalClass *self) {
  return self->vtable;
}

//  writes the data member const VTable * QV4::Heap::InternalClass::vtable
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap13InternalClass6vtable(
    QV4::Heap::InternalClass *self,
    const QV4::VTable *value) {
  self->vtable = value;
}

//  reads the data member quintptr QV4::Heap::InternalClass::protoId
extern "C" Q_DECL_EXPORT
quintptr ritual_get_3QV44Heap13InternalClass7protoId(
    QV4::Heap::InternalClass *self) {
  return self->protoId;
}

//  writes the data member quintptr QV4::Heap::InternalClass::protoId
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap13InternalClass7protoId(
    QV4::Heap::InternalClass *self,
    quintptr value) {
  self->protoId = value;
}

//  reads the data member Heap::Object * QV4::Heap::InternalClass::prototype
extern "C" Q_DECL_EXPORT
QV4::Heap::Object *ritual_get_3QV44Heap13InternalClass9prototype(
    QV4::Heap::InternalClass *self) {
  return self->prototype;
}

//  writes the data member Heap::Object * QV4::Heap::InternalClass::prototype
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap13InternalClass9prototype(
    QV4::Heap::InternalClass *self,
    QV4::Heap::Object *value) {
  self->prototype = value;
}

//  reads the data member InternalClass * QV4::Heap::InternalClass::parent
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass *ritual_get_3QV44Heap13InternalClass6parent(
    QV4::Heap::InternalClass *self) {
  return self->parent;
}

//  writes the data member InternalClass * QV4::Heap::InternalClass::parent
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap13InternalClass6parent(
    QV4::Heap::InternalClass *self,
    QV4::Heap::InternalClass *value) {
  self->parent = value;
}

//  reads the data member PropertyHash
//      QV4::Heap::InternalClass::propertyTable
extern "C" Q_DECL_EXPORT
QV4::PropertyHash *ritual_get_3QV44Heap13InternalClass13propertyTable(
    QV4::Heap::InternalClass *self) {
  return &self->propertyTable;
}

//  writes the data member PropertyHash
//      QV4::Heap::InternalClass::propertyTable
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap13InternalClass13propertyTable(
    QV4::Heap::InternalClass *self,
    const QV4::PropertyHash *value) {
  self->propertyTable = *value;
}

//  reads the data member uint QV4::Heap::InternalClass::size
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Heap13InternalClass4size(
    QV4::Heap::InternalClass *self) {
  return self->size;
}

//  writes the data member uint QV4::Heap::InternalClass::size
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap13InternalClass4size(
    QV4::Heap::InternalClass *self,
    uint value) {
  self->size = value;
}

//  reads the data member quint8
//      QV4::Heap::InternalClass::numRedundantTransitions
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV44Heap13InternalClass23numRedundantTransitions(
    QV4::Heap::InternalClass *self) {
  return self->numRedundantTransitions;
}

//  writes the data member quint8
//      QV4::Heap::InternalClass::numRedundantTransitions
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap13InternalClass23numRedundantTransitions(
    QV4::Heap::InternalClass *self,
    quint8 value) {
  self->numRedundantTransitions = value;
}

//  reads the data member quint8 QV4::Heap::InternalClass::flags
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV44Heap13InternalClass5flags(
    QV4::Heap::InternalClass *self) {
  return self->flags;
}

//  writes the data member quint8 QV4::Heap::InternalClass::flags
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap13InternalClass5flags(
    QV4::Heap::InternalClass *self,
    quint8 value) {
  self->flags = value;
}

//  QList<QV4::Heap::InternalClass *>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::Heap::InternalClass *> *ritual_list_make_QV4__Heap__InternalClass_ptr() {
  return new QList<QV4::Heap::InternalClass *>();
}

//  void QList<QV4::Heap::InternalClass *>::append(const
//      QV4::Heap::InternalClass * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__Heap__InternalClass_ptr(
    QList<QV4::Heap::InternalClass *> *self,
    QV4::Heap::InternalClass *element) {
  self->append(element);
}

//  qsizetype QList<QV4::Heap::InternalClass *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__Heap__InternalClass_ptr(
    const QList<QV4::Heap::InternalClass *> *self) {
  return self->size();
}

//  const QV4::Heap::InternalClass * &QList<QV4::Heap::InternalClass
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass *ritual_list_at_QV4__Heap__InternalClass_ptr(
    const QList<QV4::Heap::InternalClass *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QV4::Heap::InternalClass *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__Heap__InternalClass_ptr(
    QList<QV4::Heap::InternalClass *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/jsruntime/qv4internalclass.cpp, line 778, as local:qv4internalclass.cpp:updateProtoUsage
namespace QV4::Heap {
static void updateProtoUsage(Heap::Object *o, Heap::InternalClass *ic)
{
    if (ic->prototype == o)
        ic->protoId = ic->engine->newProtoId();
    for (auto &t : ic->transitions) {
        if (t.lookup)
            updateProtoUsage(o, t.lookup);
    }
}
}  // namespace QV4::Heap

//  from ../qtdeclarative/src/qml/jsruntime/qv4internalclass.cpp, line 789, as _ZN3QV44Heap13InternalClass16updateProtoUsageEPNS0_6ObjectE
namespace QV4::Heap {
inline void InternalClass::updateProtoUsage(Heap::Object *o)
{
    Q_ASSERT(isUsedAsProto());
    Heap::InternalClass *ic = engine->internalClasses(EngineBase::Class_Empty);
    Q_ASSERT(!ic->prototype);

    Heap::updateProtoUsage(o, ic);
}
}  // namespace QV4::Heap

//  -----------------------------------------------------------------------

//  void QV4::Heap::InternalClass::updateProtoUsage(Heap::Object *o)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap13InternalClass16updateProtoUsageEPNS0_6ObjectE(
    QV4::Heap::InternalClass *self,
    QV4::Heap::Object *o) {
  self->updateProtoUsage(o);
}
