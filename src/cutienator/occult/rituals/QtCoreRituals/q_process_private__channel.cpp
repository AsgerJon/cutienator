//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qprocess_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qprocess_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>
#include <QtCore/qdir.h>
#include <QtCore/qscopedvaluerollback.h>
#include <QtCore/qprocess.h>
#include <QtCore/private/qprocess_p.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qdeadlinetimer.h>
#include <QtCore/qcoreapplication.h>
#if __has_include(<paths.h>)
#include <paths.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/io/qprocess.cpp, line 392, as _ZN15QProcessPrivate7Channel5clearEv
#if QT_CONFIG(process)
inline void QProcessPrivate::Channel::clear()
{
    switch (type) {
    case PipeSource:
        Q_ASSERT(process);
        process->stdinChannel.type = Normal;
        process->stdinChannel.process = nullptr;
        break;
    case PipeSink:
        Q_ASSERT(process);
        process->stdoutChannel.type = Normal;
        process->stdoutChannel.process = nullptr;
        break;
    default:
        break;
    }

    type = Normal;
    file.clear();
    process = nullptr;
}
#endif  // QT_CONFIG(process)
//  -----------------------------------------------------------------------

#if QT_CONFIG(process)
//  void QProcessPrivate::Channel::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProcessPrivate7Channel5clearEv(
    QProcessPrivate::Channel *self) {
  self->clear();
}
#endif  // QT_CONFIG(process)

#if QT_CONFIG(process)
//  Channel &QProcessPrivate::Channel::operator=(const QString &fileName)
extern "C" Q_DECL_EXPORT
QProcessPrivate::Channel *ritual_ZN15QProcessPrivate7ChannelaSERK7QString(
    QProcessPrivate::Channel *self,
    const QString *fileName) {
  return &(self->operator=(*fileName));
}
#endif  // QT_CONFIG(process)

#if QT_CONFIG(process)
//  void QProcessPrivate::Channel::pipeTo(QProcessPrivate *other)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProcessPrivate7Channel6pipeToEPS_(
    QProcessPrivate::Channel *self,
    QProcessPrivate *other) {
  self->pipeTo(other);
}
#endif  // QT_CONFIG(process)

#if QT_CONFIG(process)
//  void QProcessPrivate::Channel::pipeFrom(QProcessPrivate *other)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProcessPrivate7Channel8pipeFromEPS_(
    QProcessPrivate::Channel *self,
    QProcessPrivate *other) {
  self->pipeFrom(other);
}
#endif  // QT_CONFIG(process)

//  QProcessPrivate::Channel::~Channel()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProcessPrivate7ChannelD1Ev(QProcessPrivate::Channel *self) {
  delete self;
}

#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)

//  QProcessPrivate::Channel::Channel()
extern "C" Q_DECL_EXPORT
QProcessPrivate::Channel *ritual_ZN15QProcessPrivate7ChannelC1Ev() {
  return new QProcessPrivate::Channel();
}

//  QProcessPrivate::Channel::Channel(const QProcessPrivate::Channel &other)
extern "C" Q_DECL_EXPORT
QProcessPrivate::Channel *ritual_ZN15QProcessPrivate7ChannelC1ERKS0_(
    const QProcessPrivate::Channel *other) {
  return new QProcessPrivate::Channel(*other);
}

//  reads the data member QString QProcessPrivate::Channel::file
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QProcessPrivate7Channel4file(
    QProcessPrivate::Channel *self) {
  return new QString(self->file);
}

//  writes the data member QString QProcessPrivate::Channel::file
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate7Channel4file(
    QProcessPrivate::Channel *self,
    const QString *value) {
  self->file = *value;
}

//  reads the data member QProcessPrivate * QProcessPrivate::Channel::process
extern "C" Q_DECL_EXPORT
QProcessPrivate *ritual_get_15QProcessPrivate7Channel7process(
    QProcessPrivate::Channel *self) {
  return self->process;
}

//  writes the data member QProcessPrivate *
//      QProcessPrivate::Channel::process
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate7Channel7process(
    QProcessPrivate::Channel *self,
    QProcessPrivate *value) {
  self->process = value;
}

#if defined(Q_OS_UNIX)
//  reads the data member QSocketNotifier *
//      QProcessPrivate::Channel::notifier
extern "C" Q_DECL_EXPORT
QSocketNotifier *ritual_get_15QProcessPrivate7Channel8notifier(
    QProcessPrivate::Channel *self) {
  return self->notifier;
}
#endif  // defined(Q_OS_UNIX)

#if defined(Q_OS_UNIX)
//  writes the data member QSocketNotifier *
//      QProcessPrivate::Channel::notifier
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate7Channel8notifier(
    QProcessPrivate::Channel *self,
    QSocketNotifier *value) {
  self->notifier = value;
}
#endif  // defined(Q_OS_UNIX)

//  reads the data member ProcessChannelType QProcessPrivate::Channel::type
extern "C" Q_DECL_EXPORT
QProcessPrivate::Channel::ProcessChannelType ritual_get_15QProcessPrivate7Channel4type(
    QProcessPrivate::Channel *self) {
  return self->type;
}

//  writes the data member ProcessChannelType QProcessPrivate::Channel::type
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate7Channel4type(
    QProcessPrivate::Channel *self,
    QProcessPrivate::Channel::ProcessChannelType value) {
  self->type = value;
}

//  reads the data member bool QProcessPrivate::Channel::closed
extern "C" Q_DECL_EXPORT
bool ritual_get_15QProcessPrivate7Channel6closed(
    QProcessPrivate::Channel *self) {
  return self->closed;
}

//  writes the data member bool QProcessPrivate::Channel::closed
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate7Channel6closed(
    QProcessPrivate::Channel *self,
    bool value) {
  self->closed = value;
}

//  reads the data member bool QProcessPrivate::Channel::append
extern "C" Q_DECL_EXPORT
bool ritual_get_15QProcessPrivate7Channel6append(
    QProcessPrivate::Channel *self) {
  return self->append;
}

//  writes the data member bool QProcessPrivate::Channel::append
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate7Channel6append(
    QProcessPrivate::Channel *self,
    bool value) {
  self->append = value;
}

#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)

//  the QMetaType of QProcessPrivate::Channel, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QProcessPrivate_Channel() {
  return new QMetaType(QMetaType::fromType<QProcessPrivate::Channel>());
}

#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)
