//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qthread_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qthread_p.h>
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

//  from src/corelib/thread/qthread.cpp, line 74, as _ZN11QThreadData11clearEventsEv
inline void QThreadData::clearEvents()
{
    for (const auto &pe : std::as_const(postEventList)) {
        if (pe.event) {
            pe.receiver->d_func()->postedEvents.fetchAndSubRelaxed(1);
            pe.event->m_posted = false;
            delete pe.event;
        }
    }
    postEventList.clear();
}
//  -----------------------------------------------------------------------

//  QThreadData::QThreadData(int initialRefCount)
extern "C" Q_DECL_EXPORT
QThreadData *ritual_ZN11QThreadDataC1Ei(int initialRefCount) {
  return new QThreadData(initialRefCount);
}

//  QThreadData *QThreadData::get2(QThread *thread)
extern "C" Q_DECL_EXPORT
QThreadData *ritual_ZN11QThreadData4get2EP7QThread(QThread *thread) {
  return QThreadData::get2(thread);
}

#if QT_CONFIG(thread)
//  void QThreadData::ref()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QThreadData3refEv(QThreadData *self) {
  self->ref();
}
#endif  // QT_CONFIG(thread)

//  bool QThreadData::hasEventDispatcher() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QThreadData18hasEventDispatcherEv(const QThreadData *self) {
  return self->hasEventDispatcher();
}

//  bool QThreadData::canWaitLocked()
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QThreadData13canWaitLockedEv(QThreadData *self) {
  return self->canWaitLocked();
}

//  void QThreadData::clearEvents()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QThreadData11clearEventsEv(QThreadData *self) {
  self->clearEvents();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>

//  reads the data member QAtomicInt QThreadData::_ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_11QThreadData4_ref(QThreadData *self) {
  return &self->_ref;
}

//  writes the data member QAtomicInt QThreadData::_ref
extern "C" Q_DECL_EXPORT
void ritual_set_11QThreadData4_ref(
    QThreadData *self,
    const QAtomicInt *value) {
  self->_ref = *value;
}

//  reads the data member int QThreadData::loopLevel
extern "C" Q_DECL_EXPORT
int ritual_get_11QThreadData9loopLevel(QThreadData *self) {
  return self->loopLevel;
}

//  writes the data member int QThreadData::loopLevel
extern "C" Q_DECL_EXPORT
void ritual_set_11QThreadData9loopLevel(QThreadData *self, int value) {
  self->loopLevel = value;
}

//  reads the data member int QThreadData::scopeLevel
extern "C" Q_DECL_EXPORT
int ritual_get_11QThreadData10scopeLevel(QThreadData *self) {
  return self->scopeLevel;
}

//  writes the data member int QThreadData::scopeLevel
extern "C" Q_DECL_EXPORT
void ritual_set_11QThreadData10scopeLevel(QThreadData *self, int value) {
  self->scopeLevel = value;
}

//  reads the data member bool QThreadData::quitNow
extern "C" Q_DECL_EXPORT
bool ritual_get_11QThreadData7quitNow(QThreadData *self) {
  return self->quitNow;
}

//  writes the data member bool QThreadData::quitNow
extern "C" Q_DECL_EXPORT
void ritual_set_11QThreadData7quitNow(QThreadData *self, bool value) {
  self->quitNow = value;
}

//  reads the data member bool QThreadData::canWait
extern "C" Q_DECL_EXPORT
bool ritual_get_11QThreadData7canWait(QThreadData *self) {
  return self->canWait;
}

//  writes the data member bool QThreadData::canWait
extern "C" Q_DECL_EXPORT
void ritual_set_11QThreadData7canWait(QThreadData *self, bool value) {
  self->canWait = value;
}

//  reads the data member bool QThreadData::isAdopted
extern "C" Q_DECL_EXPORT
bool ritual_get_11QThreadData9isAdopted(QThreadData *self) {
  return self->isAdopted;
}

//  writes the data member bool QThreadData::isAdopted
extern "C" Q_DECL_EXPORT
void ritual_set_11QThreadData9isAdopted(QThreadData *self, bool value) {
  self->isAdopted = value;
}

//  reads the data member bool QThreadData::requiresCoreApplication
extern "C" Q_DECL_EXPORT
bool ritual_get_11QThreadData23requiresCoreApplication(QThreadData *self) {
  return self->requiresCoreApplication;
}

//  writes the data member bool QThreadData::requiresCoreApplication
extern "C" Q_DECL_EXPORT
void ritual_set_11QThreadData23requiresCoreApplication(
    QThreadData *self,
    bool value) {
  self->requiresCoreApplication = value;
}
