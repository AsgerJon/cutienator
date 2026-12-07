//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qrandomaccessasyncfile_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(async_io)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qrandomaccessasyncfile_p.h>
#include <QtCore/private/qrandomaccessasyncfile_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/QSpan>
#include <cstddef>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qrandomaccessasyncfile_p.h>
#include <QtCore/private/qrandomaccessasyncfile_p_p.h>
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

//  from src/corelib/io/qrandomaccessasyncfile.cpp, line 16, as _ZN29QRandomAccessAsyncFilePrivateD1Ev
inline QRandomAccessAsyncFilePrivate::~QRandomAccessAsyncFilePrivate() = default;

//  from src/corelib/io/qrandomaccessasyncfile.cpp, line 15, as _ZN29QRandomAccessAsyncFilePrivateC1Ev
inline QRandomAccessAsyncFilePrivate::QRandomAccessAsyncFilePrivate() = default;
//  -----------------------------------------------------------------------

//  A QRandomAccessAsyncFilePrivate that Python can take functions over in. Every QRandomAccessAsyncFilePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQRandomAccessAsyncFilePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQRandomAccessAsyncFilePrivate : public QRandomAccessAsyncFilePrivate {
public:
  using QRandomAccessAsyncFilePrivate::QRandomAccessAsyncFilePrivate;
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
      CuteQRandomAccessAsyncFilePrivateCall0 cuteCall = reinterpret_cast<CuteQRandomAccessAsyncFilePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QRandomAccessAsyncFile *QRandomAccessAsyncFilePrivate::q_func()
extern "C" Q_DECL_EXPORT
QRandomAccessAsyncFile *ritual_ZN29QRandomAccessAsyncFilePrivate6q_funcEv(
    QRandomAccessAsyncFilePrivate *self) {
  return self->q_func();
}

//  const QRandomAccessAsyncFile *QRandomAccessAsyncFilePrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QRandomAccessAsyncFile *ritual_ZNK29QRandomAccessAsyncFilePrivate6q_funcEv(
    const QRandomAccessAsyncFilePrivate *self) {
  return self->q_func();
}

//  QRandomAccessAsyncFilePrivate::QRandomAccessAsyncFilePrivate()
extern "C" Q_DECL_EXPORT
QRandomAccessAsyncFilePrivate *ritual_ZN29QRandomAccessAsyncFilePrivateC1Ev() {
  return new CuteQRandomAccessAsyncFilePrivate();
}

//  QRandomAccessAsyncFilePrivate::~QRandomAccessAsyncFilePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QRandomAccessAsyncFilePrivateD1Ev(
    QRandomAccessAsyncFilePrivate *self) {
  delete self;
}

//  QRandomAccessAsyncFilePrivate
//      *QRandomAccessAsyncFilePrivate::get(QRandomAccessAsyncFile *file)
extern "C" Q_DECL_EXPORT
QRandomAccessAsyncFilePrivate *ritual_ZN29QRandomAccessAsyncFilePrivate3getEP22QRandomAccessAsyncFile(
    QRandomAccessAsyncFile *file) {
  return QRandomAccessAsyncFilePrivate::get(file);
}

//  void QRandomAccessAsyncFilePrivate::cancelAndWait(QIOOperation *op)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QRandomAccessAsyncFilePrivate13cancelAndWaitEP12QIOOperation(
    QRandomAccessAsyncFilePrivate *self,
    QIOOperation *op) {
  self->cancelAndWait(op);
}

//  void QRandomAccessAsyncFilePrivate::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QRandomAccessAsyncFilePrivate5closeEv(
    QRandomAccessAsyncFilePrivate *self) {
  self->close();
}

//  qint64 QRandomAccessAsyncFilePrivate::size() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK29QRandomAccessAsyncFilePrivate4sizeEv(
    const QRandomAccessAsyncFilePrivate *self) {
  return self->size();
}

//  QIOOperation *QRandomAccessAsyncFilePrivate::open(const QString &path,
//      QIODeviceBase::OpenMode mode)
extern "C" Q_DECL_EXPORT
QIOOperation *ritual_ZN29QRandomAccessAsyncFilePrivate4openERK7QString6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    QRandomAccessAsyncFilePrivate *self,
    const QString *path,
    int mode) {
  return self->open(
      *path,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(mode));
}

//  QIOOperation *QRandomAccessAsyncFilePrivate::flush()
extern "C" Q_DECL_EXPORT
QIOOperation *ritual_ZN29QRandomAccessAsyncFilePrivate5flushEv(
    QRandomAccessAsyncFilePrivate *self) {
  return self->flush();
}

//  QIOReadOperation *QRandomAccessAsyncFilePrivate::read(qint64 offset,
//      qint64 maxSize)
extern "C" Q_DECL_EXPORT
QIOReadOperation *ritual_ZN29QRandomAccessAsyncFilePrivate4readExx(
    QRandomAccessAsyncFilePrivate *self,
    qint64 offset,
    qint64 maxSize) {
  return self->read(offset, maxSize);
}

//  QIOWriteOperation *QRandomAccessAsyncFilePrivate::write(qint64 offset,
//      const QByteArray &data)
extern "C" Q_DECL_EXPORT
QIOWriteOperation *ritual_ZN29QRandomAccessAsyncFilePrivate5writeExRK10QByteArray(
    QRandomAccessAsyncFilePrivate *self,
    qint64 offset,
    const QByteArray *data) {
  return self->write(offset, *data);
}

//  QIOWriteOperation *QRandomAccessAsyncFilePrivate::write(qint64 offset,
//      QByteArray &&data)
extern "C" Q_DECL_EXPORT
QIOWriteOperation *ritual_ZN29QRandomAccessAsyncFilePrivate5writeExO10QByteArray(
    QRandomAccessAsyncFilePrivate *self,
    qint64 offset,
    QByteArray *data) {
  return self->write(offset, std::move(*data));
}

//  QIOVectoredReadOperation *QRandomAccessAsyncFilePrivate::readInto(qint64
//      offset, QSpan<std::byte> buffer)
extern "C" Q_DECL_EXPORT
QIOVectoredReadOperation *ritual_ZN29QRandomAccessAsyncFilePrivate8readIntoEx5QSpanISt4byteLm18446744073709551615EE(
    QRandomAccessAsyncFilePrivate *self,
    qint64 offset,
    const QSpan<std::byte> *buffer) {
  return self->readInto(offset, *buffer);
}

//  QIOVectoredWriteOperation
//      *QRandomAccessAsyncFilePrivate::writeFrom(qint64 offset, QSpan<const
//      std::byte> buffer)
extern "C" Q_DECL_EXPORT
QIOVectoredWriteOperation *ritual_ZN29QRandomAccessAsyncFilePrivate9writeFromEx5QSpanIKSt4byteLm18446744073709551615EE(
    QRandomAccessAsyncFilePrivate *self,
    qint64 offset,
    const QSpan<const std::byte> *buffer) {
  return self->writeFrom(offset, *buffer);
}

//  QIOVectoredReadOperation *QRandomAccessAsyncFilePrivate::readInto(qint64
//      offset, QSpan<const QSpan<std::byte>> buffers)
extern "C" Q_DECL_EXPORT
QIOVectoredReadOperation *ritual_ZN29QRandomAccessAsyncFilePrivate8readIntoEx5QSpanIKS0_ISt4byteLm18446744073709551615EELm18446744073709551615EE(
    QRandomAccessAsyncFilePrivate *self,
    qint64 offset,
    const QSpan<const QSpan<std::byte>> *buffers) {
  return self->readInto(offset, *buffers);
}

//  QIOVectoredWriteOperation
//      *QRandomAccessAsyncFilePrivate::writeFrom(qint64 offset, QSpan<const
//      QSpan<const std::byte>> buffers)
extern "C" Q_DECL_EXPORT
QIOVectoredWriteOperation *ritual_ZN29QRandomAccessAsyncFilePrivate9writeFromEx5QSpanIKS0_IKSt4byteLm18446744073709551615EELm18446744073709551615EE(
    QRandomAccessAsyncFilePrivate *self,
    qint64 offset,
    const QSpan<const QSpan<const std::byte>> *buffers) {
  return self->writeFrom(offset, *buffers);
}

//  void QRandomAccessAsyncFilePrivate::checkValid() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK29QRandomAccessAsyncFilePrivate10checkValidEv(
    const QRandomAccessAsyncFilePrivate *self) {
  self->checkValid();
}

#endif  // QT_CONFIG(async_io)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(async_io)

//  a Python function taken by a CuteQRandomAccessAsyncFilePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRandomAccessAsyncFilePrivate(
    QRandomAccessAsyncFilePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRandomAccessAsyncFilePrivate *>(self)->take(key, call);
}

//  the QMetaType of QRandomAccessAsyncFilePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRandomAccessAsyncFilePrivate() {
  return new QMetaType(QMetaType::fromType<QRandomAccessAsyncFilePrivate>());
}

#endif  // QT_CONFIG(async_io)
