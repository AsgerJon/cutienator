//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgnode_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/qsgnode.h>
#include <QtQuick/private/qsgnode_p.h>
#include <QtQuick/private/qsgrenderer_p.h>
#include <QtQuick/private/qsgnodeupdater_p.h>
#include <QtQuick/qsgmaterial.h>
#include <algorithm>
#include "limits.h"
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgnode.cpp, line 360, as _ZN14QSGNodePrivate15mutabilityGroupEPK7QSGNode
inline quint8 QSGNodePrivate::mutabilityGroup(const QSGNode *node)
{
    return !node->d_ptr.isNull()
               ? node->d_ptr->m_mutabilityGroup
               : 0;
}

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgnode.cpp, line 372, as _ZN14QSGNodePrivate27setMutabilityGroupOfSubtreeEP7QSGNodeh
inline void QSGNodePrivate::setMutabilityGroupOfSubtree(QSGNode *node, quint8 group)
{
    Q_ASSERT((group & 0xf) == group);

    const quint8 currentMutabilityGroup = mutabilityGroup(node);
    if (currentMutabilityGroup != group) {
        if (node->d_ptr.isNull())
            node->d_ptr.reset(new QSGNodePrivate());
        node->d_ptr->m_mutabilityGroup = group;
        node->markDirty(QSGNode::DirtyGeometry);
    }

    for (int i = 0; i < node->childCount(); ++i)
        QSGNodePrivate::setMutabilityGroupOfSubtree(node->childAtIndex(i), group);
}
//  -----------------------------------------------------------------------

//  QSGNodePrivate::QSGNodePrivate()
extern "C" Q_DECL_EXPORT
QSGNodePrivate *ritual_ZN14QSGNodePrivateC1Ev() {
  return new QSGNodePrivate();
}

//  QSGNodePrivate::~QSGNodePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSGNodePrivateD1Ev(QSGNodePrivate *self) {
  delete self;
}

//  quint8 QSGNodePrivate::mutabilityGroup(const QSGNode *node)
extern "C" Q_DECL_EXPORT
quint8 ritual_ZN14QSGNodePrivate15mutabilityGroupEPK7QSGNode(
    const QSGNode *node) {
  return QSGNodePrivate::mutabilityGroup(node);
}

//  void QSGNodePrivate::setMutabilityGroupOfSubtree(QSGNode *node, quint8
//      mutabilityGroup)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSGNodePrivate27setMutabilityGroupOfSubtreeEP7QSGNodeh(
    QSGNode *node,
    quint8 mutabilityGroup) {
  QSGNodePrivate::setMutabilityGroupOfSubtree(node, mutabilityGroup);
}

#if defined(QSG_RUNTIME_DESCRIPTION)
//  void QSGNodePrivate::setDescription(QSGNode *node, const QString
//      &description)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSGNodePrivate14setDescriptionEP7QSGNodeRK7QString(
    QSGNode *node,
    const QString *description) {
  QSGNodePrivate::setDescription(node, *description);
}
#endif  // defined(QSG_RUNTIME_DESCRIPTION)

#if defined(QSG_RUNTIME_DESCRIPTION)
//  QString QSGNodePrivate::description(const QSGNode *node)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QSGNodePrivate11descriptionEPK7QSGNode(
    const QSGNode *node) {
  return new QString(QSGNodePrivate::description(node));
}
#endif  // defined(QSG_RUNTIME_DESCRIPTION)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGNodePrivate::QSGNodePrivate(const QSGNodePrivate &other)
extern "C" Q_DECL_EXPORT
QSGNodePrivate *ritual_ZN14QSGNodePrivateC1ERKS_(
    const QSGNodePrivate *other) {
  return new QSGNodePrivate(*other);
}

#if defined(QSG_RUNTIME_DESCRIPTION)
//  reads the data member QString QSGNodePrivate::descr
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QSGNodePrivate5descr(QSGNodePrivate *self) {
  return new QString(self->descr);
}
#endif  // defined(QSG_RUNTIME_DESCRIPTION)

#if defined(QSG_RUNTIME_DESCRIPTION)
//  writes the data member QString QSGNodePrivate::descr
extern "C" Q_DECL_EXPORT
void ritual_set_14QSGNodePrivate5descr(
    QSGNodePrivate *self,
    const QString *value) {
  self->descr = *value;
}
#endif  // defined(QSG_RUNTIME_DESCRIPTION)

//  reads the data member quint8 QSGNodePrivate::m_mutabilityGroup
extern "C" Q_DECL_EXPORT
quint8 ritual_get_14QSGNodePrivate17m_mutabilityGroup(QSGNodePrivate *self) {
  return self->m_mutabilityGroup;
}

//  writes the data member quint8 QSGNodePrivate::m_mutabilityGroup
extern "C" Q_DECL_EXPORT
void ritual_set_14QSGNodePrivate17m_mutabilityGroup(
    QSGNodePrivate *self,
    quint8 value) {
  self->m_mutabilityGroup = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGNodePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGNodePrivate() {
  return new QMetaType(QMetaType::fromType<QSGNodePrivate>());
}
