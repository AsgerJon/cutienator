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

//  from src/gui/text/qtextdocument_p.cpp, line 108, as _ZN16QTextUndoCommand8tryMergeERKS_
inline bool QTextUndoCommand::tryMerge(const QTextUndoCommand &other)
{
    if (command != other.command)
        return false;

    if (command == Inserted
        && (pos + length == other.pos)
        && (strPos + length == other.strPos)
        && format == other.format) {

        length += other.length;
        return true;
    }

    // removal to the 'right' using 'Delete' key
    if (command == Removed
        && pos == other.pos
        && (strPos + length == other.strPos)
        && format == other.format) {

        length += other.length;
        return true;
    }

    // removal to the 'left' using 'Backspace'
    if (command == Removed
        && (other.pos + other.length == pos)
        && (other.strPos + other.length == strPos)
        && (format == other.format)) {

        int l = length;
        (*this) = other;

        length += l;
        return true;
    }

    return false;
}
//  -----------------------------------------------------------------------

//  bool QTextUndoCommand::tryMerge(const QTextUndoCommand &other)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QTextUndoCommand8tryMergeERKS_(
    QTextUndoCommand *self,
    const QTextUndoCommand *other) {
  return self->tryMerge(*other);
}

//  QTextUndoCommand::~QTextUndoCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTextUndoCommandD1Ev(QTextUndoCommand *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QTextUndoCommand::QTextUndoCommand()
extern "C" Q_DECL_EXPORT
QTextUndoCommand *ritual_ZN16QTextUndoCommandC1Ev() {
  return new QTextUndoCommand();
}

//  QTextUndoCommand::QTextUndoCommand(const QTextUndoCommand &other)
extern "C" Q_DECL_EXPORT
QTextUndoCommand *ritual_ZN16QTextUndoCommandC1ERKS_(
    const QTextUndoCommand *other) {
  return new QTextUndoCommand(*other);
}

//  reads the data member quint16 QTextUndoCommand::command
extern "C" Q_DECL_EXPORT
quint16 ritual_get_16QTextUndoCommand7command(QTextUndoCommand *self) {
  return self->command;
}

//  writes the data member quint16 QTextUndoCommand::command
extern "C" Q_DECL_EXPORT
void ritual_set_16QTextUndoCommand7command(
    QTextUndoCommand *self,
    quint16 value) {
  self->command = value;
}

//  reads the data member uint QTextUndoCommand::block_part
extern "C" Q_DECL_EXPORT
uint ritual_get_16QTextUndoCommand10block_part(QTextUndoCommand *self) {
  return self->block_part;
}

//  writes the data member uint QTextUndoCommand::block_part
extern "C" Q_DECL_EXPORT
void ritual_set_16QTextUndoCommand10block_part(
    QTextUndoCommand *self,
    uint value) {
  self->block_part = value;
}

//  reads the data member uint QTextUndoCommand::block_end
extern "C" Q_DECL_EXPORT
uint ritual_get_16QTextUndoCommand9block_end(QTextUndoCommand *self) {
  return self->block_end;
}

//  writes the data member uint QTextUndoCommand::block_end
extern "C" Q_DECL_EXPORT
void ritual_set_16QTextUndoCommand9block_end(
    QTextUndoCommand *self,
    uint value) {
  self->block_end = value;
}

//  reads the data member uint QTextUndoCommand::block_padding
extern "C" Q_DECL_EXPORT
uint ritual_get_16QTextUndoCommand13block_padding(QTextUndoCommand *self) {
  return self->block_padding;
}

//  writes the data member uint QTextUndoCommand::block_padding
extern "C" Q_DECL_EXPORT
void ritual_set_16QTextUndoCommand13block_padding(
    QTextUndoCommand *self,
    uint value) {
  self->block_padding = value;
}

//  reads the data member quint8 QTextUndoCommand::operation
extern "C" Q_DECL_EXPORT
quint8 ritual_get_16QTextUndoCommand9operation(QTextUndoCommand *self) {
  return self->operation;
}

//  writes the data member quint8 QTextUndoCommand::operation
extern "C" Q_DECL_EXPORT
void ritual_set_16QTextUndoCommand9operation(
    QTextUndoCommand *self,
    quint8 value) {
  self->operation = value;
}

//  reads the data member int QTextUndoCommand::format
extern "C" Q_DECL_EXPORT
int ritual_get_16QTextUndoCommand6format(QTextUndoCommand *self) {
  return self->format;
}

//  writes the data member int QTextUndoCommand::format
extern "C" Q_DECL_EXPORT
void ritual_set_16QTextUndoCommand6format(
    QTextUndoCommand *self,
    int value) {
  self->format = value;
}

//  reads the data member quint32 QTextUndoCommand::strPos
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QTextUndoCommand6strPos(QTextUndoCommand *self) {
  return self->strPos;
}

//  writes the data member quint32 QTextUndoCommand::strPos
extern "C" Q_DECL_EXPORT
void ritual_set_16QTextUndoCommand6strPos(
    QTextUndoCommand *self,
    quint32 value) {
  self->strPos = value;
}

//  reads the data member quint32 QTextUndoCommand::pos
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QTextUndoCommand3pos(QTextUndoCommand *self) {
  return self->pos;
}

//  writes the data member quint32 QTextUndoCommand::pos
extern "C" Q_DECL_EXPORT
void ritual_set_16QTextUndoCommand3pos(
    QTextUndoCommand *self,
    quint32 value) {
  self->pos = value;
}

//  reads the data member quint32 QTextUndoCommand::revision
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QTextUndoCommand8revision(QTextUndoCommand *self) {
  return self->revision;
}

//  writes the data member quint32 QTextUndoCommand::revision
extern "C" Q_DECL_EXPORT
void ritual_set_16QTextUndoCommand8revision(
    QTextUndoCommand *self,
    quint32 value) {
  self->revision = value;
}

//  QList<QTextUndoCommand>::QList()
extern "C" Q_DECL_EXPORT
QList<QTextUndoCommand> *ritual_list_make_QTextUndoCommand() {
  return new QList<QTextUndoCommand>();
}

//  void QList<QTextUndoCommand>::append(const QTextUndoCommand &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTextUndoCommand(
    QList<QTextUndoCommand> *self,
    const QTextUndoCommand *element) {
  self->append(*element);
}

//  qsizetype QList<QTextUndoCommand>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTextUndoCommand(
    const QList<QTextUndoCommand> *self) {
  return self->size();
}

//  const QTextUndoCommand &QList<QTextUndoCommand>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTextUndoCommand *ritual_list_at_QTextUndoCommand(
    const QList<QTextUndoCommand> *self,
    long long index) {
  return new QTextUndoCommand(self->at(index));
}

//  QList<QTextUndoCommand>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTextUndoCommand(QList<QTextUndoCommand> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextUndoCommand, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextUndoCommand() {
  return new QMetaType(QMetaType::fromType<QTextUndoCommand>());
}

//  the QMetaType of QList<QTextUndoCommand>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTextUndoCommand() {
  return new QMetaType(QMetaType::fromType<QList<QTextUndoCommand>>());
}

//  the QMetaSequence of QList<QTextUndoCommand>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTextUndoCommand() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTextUndoCommand>>());
}
