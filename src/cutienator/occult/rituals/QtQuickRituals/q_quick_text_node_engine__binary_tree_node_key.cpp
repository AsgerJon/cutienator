//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktextnodeengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktextnodeengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktextnodeengine_p.h>
#include <QtCore/qpoint.h>
#include <QtGui/qabstracttextdocumentlayout.h>
#include <QtGui/qrawfont.h>
#include <QtGui/qtextdocument.h>
#include <QtGui/qtextlayout.h>
#include <QtGui/qtextobject.h>
#include <QtGui/qtexttable.h>
#include <QtGui/qtextlist.h>
#include <QtGui/qimageiohandler.h>
#include <QtQuick/private/qquicktext_p.h>
#include <QtGui/private/qtextdocumentlayout_p.h>
#include <QtGui/private/qtextimagehandler_p.h>
#include <QtGui/private/qrawfont_p.h>
#include <QtGui/private/qglyphrun_p.h>
#include <QtQuick/private/qquickitem_p.h>
#include <QtQuick/private/qsgdistancefieldglyphnode_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/qpa/qplatformtheme.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 60, as _ZN20QQuickTextNodeEngine17BinaryTreeNodeKeyC1EPNS_14BinaryTreeNodeE
inline QQuickTextNodeEngine::BinaryTreeNodeKey::BinaryTreeNodeKey(BinaryTreeNode *node)
    : fontEngine(QRawFontPrivate::get(node->glyphRun.rawFont())->fontEngine)
    , clipNode(node->clipNode)
    , color(node->color.rgba())
    , selectionState(node->selectionState)
{
}
//  -----------------------------------------------------------------------

//  QQuickTextNodeEngine::BinaryTreeNodeKey::BinaryTreeNodeKey(BinaryTreeNode
//      *node)
extern "C" Q_DECL_EXPORT
QQuickTextNodeEngine::BinaryTreeNodeKey *ritual_ZN20QQuickTextNodeEngine17BinaryTreeNodeKeyC1EPNS_14BinaryTreeNodeE(
    QQuickTextNodeEngine::BinaryTreeNode *node) {
  return new QQuickTextNodeEngine::BinaryTreeNodeKey(node);
}

//  bool QQuickTextNodeEngine::BinaryTreeNodeKey::operator==(const
//      BinaryTreeNodeKey &otherKey) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQuickTextNodeEngine17BinaryTreeNodeKeyeqERKS0_(
    const QQuickTextNodeEngine::BinaryTreeNodeKey *self,
    const QQuickTextNodeEngine::BinaryTreeNodeKey *otherKey) {
  return self->operator==(*otherKey);
}

//  QQuickTextNodeEngine::BinaryTreeNodeKey::~BinaryTreeNodeKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine17BinaryTreeNodeKeyD1Ev(
    QQuickTextNodeEngine::BinaryTreeNodeKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickTextNodeEngine::BinaryTreeNodeKey::BinaryTreeNodeKey(const
//      QQuickTextNodeEngine::BinaryTreeNodeKey &other)
extern "C" Q_DECL_EXPORT
QQuickTextNodeEngine::BinaryTreeNodeKey *ritual_ZN20QQuickTextNodeEngine17BinaryTreeNodeKeyC1ERKS0_(
    const QQuickTextNodeEngine::BinaryTreeNodeKey *other) {
  return new QQuickTextNodeEngine::BinaryTreeNodeKey(*other);
}

//  reads the data member QFontEngine *
//      QQuickTextNodeEngine::BinaryTreeNodeKey::fontEngine
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_get_20QQuickTextNodeEngine17BinaryTreeNodeKey10fontEngine(
    QQuickTextNodeEngine::BinaryTreeNodeKey *self) {
  return self->fontEngine;
}

//  writes the data member QFontEngine *
//      QQuickTextNodeEngine::BinaryTreeNodeKey::fontEngine
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine17BinaryTreeNodeKey10fontEngine(
    QQuickTextNodeEngine::BinaryTreeNodeKey *self,
    QFontEngine *value) {
  self->fontEngine = value;
}

//  reads the data member QQuickDefaultClipNode *
//      QQuickTextNodeEngine::BinaryTreeNodeKey::clipNode
extern "C" Q_DECL_EXPORT
QQuickDefaultClipNode *ritual_get_20QQuickTextNodeEngine17BinaryTreeNodeKey8clipNode(
    QQuickTextNodeEngine::BinaryTreeNodeKey *self) {
  return self->clipNode;
}

//  writes the data member QQuickDefaultClipNode *
//      QQuickTextNodeEngine::BinaryTreeNodeKey::clipNode
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine17BinaryTreeNodeKey8clipNode(
    QQuickTextNodeEngine::BinaryTreeNodeKey *self,
    QQuickDefaultClipNode *value) {
  self->clipNode = value;
}

//  reads the data member QRgb QQuickTextNodeEngine::BinaryTreeNodeKey::color
extern "C" Q_DECL_EXPORT
QRgb ritual_get_20QQuickTextNodeEngine17BinaryTreeNodeKey5color(
    QQuickTextNodeEngine::BinaryTreeNodeKey *self) {
  return self->color;
}

//  writes the data member QRgb
//      QQuickTextNodeEngine::BinaryTreeNodeKey::color
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine17BinaryTreeNodeKey5color(
    QQuickTextNodeEngine::BinaryTreeNodeKey *self,
    QRgb value) {
  self->color = value;
}

//  reads the data member int
//      QQuickTextNodeEngine::BinaryTreeNodeKey::selectionState
extern "C" Q_DECL_EXPORT
int ritual_get_20QQuickTextNodeEngine17BinaryTreeNodeKey14selectionState(
    QQuickTextNodeEngine::BinaryTreeNodeKey *self) {
  return self->selectionState;
}

//  writes the data member int
//      QQuickTextNodeEngine::BinaryTreeNodeKey::selectionState
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine17BinaryTreeNodeKey14selectionState(
    QQuickTextNodeEngine::BinaryTreeNodeKey *self,
    int value) {
  self->selectionState = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTextNodeEngine::BinaryTreeNodeKey, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTextNodeEngine_BinaryTreeNodeKey() {
  return new QMetaType(QMetaType::fromType<QQuickTextNodeEngine::BinaryTreeNodeKey>());
}
