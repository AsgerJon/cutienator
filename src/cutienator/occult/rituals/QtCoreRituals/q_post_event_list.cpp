//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qthread_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qthread_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qthread.h>
#include <QtCore/private/qthread_p.h>
#include <QtCore/qabstracteventdispatcher.h>
#include <QtCore/qbindingstorage.h>
#include <QtCore/private/qcoreapplication_p.h>
#include <QtCore/qeventloop.h>
#include <QtCore/qmutex.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/corelib/thread/qthread.cpp, line 23, as _ZN14QPostEventList8addEventERK10QPostEvent
inline void QPostEventList::addEvent(const QPostEvent &ev)
{
    int priority = ev.priority;
    if (isEmpty() ||
            constLast().priority >= priority ||
            insertionOffset >= size()) {
        // optimization: we can simply append if the last event in
        // the queue has higher or equal priority
        append(ev);
    } else {
        // insert event in descending priority order, using upper
        // bound for a given priority (to ensure proper ordering
        // of events with the same priority)
        QPostEventList::iterator at = std::upper_bound(begin() + insertionOffset, end(), ev);
        insert(at, ev);
    }
}
//  -----------------------------------------------------------------------

//  QPostEventList::QPostEventList()
extern "C" Q_DECL_EXPORT
QPostEventList *ritual_ZN14QPostEventListC1Ev() {
  return new QPostEventList();
}

//  void QPostEventList::addEvent(const QPostEvent &ev)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QPostEventList8addEventERK10QPostEvent(
    QPostEventList *self,
    const QPostEvent *ev) {
  self->addEvent(*ev);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QPostEventList::recursion
extern "C" Q_DECL_EXPORT
int ritual_get_14QPostEventList9recursion(QPostEventList *self) {
  return self->recursion;
}

//  writes the data member int QPostEventList::recursion
extern "C" Q_DECL_EXPORT
void ritual_set_14QPostEventList9recursion(QPostEventList *self, int value) {
  self->recursion = value;
}

//  reads the data member qsizetype QPostEventList::startOffset
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_14QPostEventList11startOffset(QPostEventList *self) {
  return self->startOffset;
}

//  writes the data member qsizetype QPostEventList::startOffset
extern "C" Q_DECL_EXPORT
void ritual_set_14QPostEventList11startOffset(
    QPostEventList *self,
    qsizetype value) {
  self->startOffset = value;
}

//  reads the data member qsizetype QPostEventList::insertionOffset
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_14QPostEventList15insertionOffset(
    QPostEventList *self) {
  return self->insertionOffset;
}

//  writes the data member qsizetype QPostEventList::insertionOffset
extern "C" Q_DECL_EXPORT
void ritual_set_14QPostEventList15insertionOffset(
    QPostEventList *self,
    qsizetype value) {
  self->insertionOffset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPostEventList, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPostEventList() {
  return new QMetaType(QMetaType::fromType<QPostEventList>());
}
