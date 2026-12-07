//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qdestructionidandtypecollector_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qdestructionidandtypecollector_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QList>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qdestructionidandtypecollector_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/core/nodes/qdestructionidandtypecollector.cpp, line 10, as _ZN8Qt3DCore30QDestructionIdAndTypeCollectorC1EPNS_5QNodeE
namespace Qt3DCore {
inline QDestructionIdAndTypeCollector::QDestructionIdAndTypeCollector(QNode *rootNode)
{
    QNodeVisitor visitor;
    visitor.traverse(rootNode, this, &QDestructionIdAndTypeCollector::collectIdAndType);
}
}  // namespace Qt3DCore
//  -----------------------------------------------------------------------

//  Qt3DCore::QDestructionIdAndTypeCollector::QDestructionIdAndTypeCollector(
//      QNode *rootNode)
extern "C" Q_DECL_EXPORT
Qt3DCore::QDestructionIdAndTypeCollector *ritual_ZN8Qt3DCore30QDestructionIdAndTypeCollectorC1EPNS_5QNodeE(
    Qt3DCore::QNode *rootNode) {
  return new Qt3DCore::QDestructionIdAndTypeCollector(rootNode);
}

//  QList<QNodeIdTypePair>
//      Qt3DCore::QDestructionIdAndTypeCollector::subtreeIdsAndTypes() const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeIdTypePair> *ritual_ZNK8Qt3DCore30QDestructionIdAndTypeCollector18subtreeIdsAndTypesEv(
    const Qt3DCore::QDestructionIdAndTypeCollector *self) {
  return new QList<Qt3DCore::QNodeIdTypePair>(self->subtreeIdsAndTypes());
}

//  void Qt3DCore::QDestructionIdAndTypeCollector::collectIdAndType(QNode
//      *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore30QDestructionIdAndTypeCollector16collectIdAndTypeEPNS_5QNodeE(
    Qt3DCore::QDestructionIdAndTypeCollector *self,
    Qt3DCore::QNode *node) {
  self->collectIdAndType(node);
}

//  Qt3DCore::QDestructionIdAndTypeCollector::~QDestructionIdAndTypeCollector
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore30QDestructionIdAndTypeCollectorD1Ev(
    Qt3DCore::QDestructionIdAndTypeCollector *self) {
  delete self;
}

//  a QList<Qt3DCore::QNodeIdTypePair> a ritual of
//      Qt3DCore::QDestructionIdAndTypeCollector gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DCore_QDestructionIdAndTypeCollector__QList_Qt3DCore_QNodeIdTypePair(
    QList<Qt3DCore::QNodeIdTypePair> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnode.h>

//  Qt3DCore::QDestructionIdAndTypeCollector::QDestructionIdAndTypeCollector(
//      const Qt3DCore::QDestructionIdAndTypeCollector &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::QDestructionIdAndTypeCollector *ritual_ZN8Qt3DCore30QDestructionIdAndTypeCollectorC1ERKS0_(
    const Qt3DCore::QDestructionIdAndTypeCollector *other) {
  return new Qt3DCore::QDestructionIdAndTypeCollector(*other);
}

//  reads the data member QList<QNodeIdTypePair>
//      Qt3DCore::QDestructionIdAndTypeCollector::m_subtreeIdsAndTypes
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeIdTypePair> *ritual_get_8Qt3DCore30QDestructionIdAndTypeCollector20m_subtreeIdsAndTypes(
    Qt3DCore::QDestructionIdAndTypeCollector *self) {
  return &self->m_subtreeIdsAndTypes;
}

//  writes the data member QList<QNodeIdTypePair>
//      Qt3DCore::QDestructionIdAndTypeCollector::m_subtreeIdsAndTypes
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore30QDestructionIdAndTypeCollector20m_subtreeIdsAndTypes(
    Qt3DCore::QDestructionIdAndTypeCollector *self,
    const QList<Qt3DCore::QNodeIdTypePair> *value) {
  self->m_subtreeIdsAndTypes = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QDestructionIdAndTypeCollector, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QDestructionIdAndTypeCollector() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QDestructionIdAndTypeCollector>());
}
