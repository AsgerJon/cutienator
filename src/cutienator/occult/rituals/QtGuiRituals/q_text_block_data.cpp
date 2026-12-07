//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextdocument_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextdocument_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qtools_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qscopedvaluerollback.h>
#include <QtGui/private/qtextdocument_p.h>
#include <QtGui/qtextdocument.h>
#include <QtGui/qtextformat.h>
#include <QtGui/private/qtextformat_p.h>
#include <QtGui/private/qtextobject_p.h>
#include <QtGui/qtextcursor.h>
#include <QtGui/private/qtextimagehandler_p.h>
#include <QtGui/private/qtextcursor_p.h>
#include <QtGui/private/qtextdocumentlayout_p.h>
#include <QtGui/qtexttable.h>
#include <QtGui/private/qtextengine_p.h>
#include <QtCore/q20utility.h>
#include <stdlib.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/text/qtextdocument_p.cpp, line 88, as _ZNK14QTextBlockData10invalidateEv
inline void QTextBlockData::invalidate() const
{
    if (layout)
        layout->engine()->invalidate();
}
//  -----------------------------------------------------------------------

//  void QTextBlockData::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QTextBlockData10initializeEv(QTextBlockData *self) {
  self->initialize();
}

//  void QTextBlockData::invalidate() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14QTextBlockData10invalidateEv(const QTextBlockData *self) {
  self->invalidate();
}

//  void QTextBlockData::free()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QTextBlockData4freeEv(QTextBlockData *self) {
  self->free();
}

//  QTextBlockData::~QTextBlockData()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QTextBlockDataD1Ev(QTextBlockData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextBlockData::QTextBlockData()
extern "C" Q_DECL_EXPORT
QTextBlockData *ritual_ZN14QTextBlockDataC1Ev() {
  return new QTextBlockData();
}

//  QTextBlockData::QTextBlockData(const QTextBlockData &other)
extern "C" Q_DECL_EXPORT
QTextBlockData *ritual_ZN14QTextBlockDataC1ERKS_(
    const QTextBlockData *other) {
  return new QTextBlockData(*other);
}

//  reads the data member int QTextBlockData::format
extern "C" Q_DECL_EXPORT
int ritual_get_14QTextBlockData6format(QTextBlockData *self) {
  return self->format;
}

//  writes the data member int QTextBlockData::format
extern "C" Q_DECL_EXPORT
void ritual_set_14QTextBlockData6format(QTextBlockData *self, int value) {
  self->format = value;
}

//  reads the data member QTextLayout * QTextBlockData::layout
extern "C" Q_DECL_EXPORT
QTextLayout *ritual_get_14QTextBlockData6layout(QTextBlockData *self) {
  return self->layout;
}

//  writes the data member QTextLayout * QTextBlockData::layout
extern "C" Q_DECL_EXPORT
void ritual_set_14QTextBlockData6layout(
    QTextBlockData *self,
    QTextLayout *value) {
  self->layout = value;
}

//  reads the data member QTextBlockUserData * QTextBlockData::userData
extern "C" Q_DECL_EXPORT
QTextBlockUserData *ritual_get_14QTextBlockData8userData(
    QTextBlockData *self) {
  return self->userData;
}

//  writes the data member QTextBlockUserData * QTextBlockData::userData
extern "C" Q_DECL_EXPORT
void ritual_set_14QTextBlockData8userData(
    QTextBlockData *self,
    QTextBlockUserData *value) {
  self->userData = value;
}

//  reads the data member int QTextBlockData::userState
extern "C" Q_DECL_EXPORT
int ritual_get_14QTextBlockData9userState(QTextBlockData *self) {
  return self->userState;
}

//  writes the data member int QTextBlockData::userState
extern "C" Q_DECL_EXPORT
void ritual_set_14QTextBlockData9userState(QTextBlockData *self, int value) {
  self->userState = value;
}

//  reads the data member int QTextBlockData::revision
extern "C" Q_DECL_EXPORT
int ritual_get_14QTextBlockData8revision(QTextBlockData *self) {
  return self->revision;
}

//  writes the data member int QTextBlockData::revision
extern "C" Q_DECL_EXPORT
void ritual_set_14QTextBlockData8revision(QTextBlockData *self, int value) {
  self->revision = value;
}

//  reads the data member uint QTextBlockData::hidden
extern "C" Q_DECL_EXPORT
uint ritual_get_14QTextBlockData6hidden(QTextBlockData *self) {
  return self->hidden;
}

//  writes the data member uint QTextBlockData::hidden
extern "C" Q_DECL_EXPORT
void ritual_set_14QTextBlockData6hidden(QTextBlockData *self, uint value) {
  self->hidden = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextBlockData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextBlockData() {
  return new QMetaType(QMetaType::fromType<QTextBlockData>());
}
