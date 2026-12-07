//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextobject_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/qtextobject.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qtextobject.h>
#include <QtGui/private/qtextobject_p.h>
#include <QtGui/private/qtextcursor_p.h>
#include <QtGui/qtextdocument.h>
#include <QtGui/private/qtextformat_p.h>
#include <QtGui/private/qtextdocument_p.h>
#include <QtGui/qtextcursor.h>
#include <QtGui/qtextlist.h>
#include <QtGui/qabstracttextdocumentlayout.h>
#include <QtGui/private/qtextengine_p.h>
#include <QtCore/qdebug.h>
#include <algorithm>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/text/qtextobject.cpp, line 166, as _ZN22QTextBlockGroupPrivate15markBlocksDirtyEv
inline void QTextBlockGroupPrivate::markBlocksDirty()
{
    for (int i = 0; i < blocks.size(); ++i) {
        const QTextBlock &block = blocks.at(i);
        pieceTable->documentChange(block.position(), block.length());
    }
}
//  -----------------------------------------------------------------------

//  A QTextBlockGroupPrivate that Python can take functions over in. Every QTextBlockGroupPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQTextBlockGroupPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQTextBlockGroupPrivate : public QTextBlockGroupPrivate {
public:
  using QTextBlockGroupPrivate::QTextBlockGroupPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTextBlockGroupPrivateCall0 cuteCall = reinterpret_cast<CuteQTextBlockGroupPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QTextBlockGroup *QTextBlockGroupPrivate::q_func()
extern "C" Q_DECL_EXPORT
QTextBlockGroup *ritual_ZN22QTextBlockGroupPrivate6q_funcEv(
    QTextBlockGroupPrivate *self) {
  return self->q_func();
}

//  const QTextBlockGroup *QTextBlockGroupPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QTextBlockGroup *ritual_ZNK22QTextBlockGroupPrivate6q_funcEv(
    const QTextBlockGroupPrivate *self) {
  return self->q_func();
}

//  QTextBlockGroupPrivate::QTextBlockGroupPrivate(QTextDocument *doc)
extern "C" Q_DECL_EXPORT
QTextBlockGroupPrivate *ritual_ZN22QTextBlockGroupPrivateC1EP13QTextDocument(
    QTextDocument *doc) {
  return new CuteQTextBlockGroupPrivate(doc);
}

//  void QTextBlockGroupPrivate::markBlocksDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QTextBlockGroupPrivate15markBlocksDirtyEv(
    QTextBlockGroupPrivate *self) {
  self->markBlocksDirty();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member BlockList QTextBlockGroupPrivate::blocks
extern "C" Q_DECL_EXPORT
QList<QTextBlock> *ritual_get_22QTextBlockGroupPrivate6blocks(
    QTextBlockGroupPrivate *self) {
  return &self->blocks;
}

//  writes the data member BlockList QTextBlockGroupPrivate::blocks
extern "C" Q_DECL_EXPORT
void ritual_set_22QTextBlockGroupPrivate6blocks(
    QTextBlockGroupPrivate *self,
    const QList<QTextBlock> *value) {
  self->blocks = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQTextBlockGroupPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTextBlockGroupPrivate(
    QTextBlockGroupPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTextBlockGroupPrivate *>(self)->take(key, call);
}

//  the QMetaType of QTextBlockGroupPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextBlockGroupPrivate() {
  return new QMetaType(QMetaType::fromType<QTextBlockGroupPrivate>());
}
