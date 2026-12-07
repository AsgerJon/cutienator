//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qioring_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qioring_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QIORingRequestOffsetFdBase::~QIORingRequestOffsetFdBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QIORingRequestOffsetFdBaseD1Ev(
    QIORingRequestOffsetFdBase *self) {
  delete self;
}

#endif  // (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))

//  QIORingRequestOffsetFdBase::QIORingRequestOffsetFdBase()
extern "C" Q_DECL_EXPORT
QIORingRequestOffsetFdBase *ritual_ZN26QIORingRequestOffsetFdBaseC1Ev() {
  return new QIORingRequestOffsetFdBase();
}

//  QIORingRequestOffsetFdBase::QIORingRequestOffsetFdBase(const
//      QIORingRequestOffsetFdBase &other)
extern "C" Q_DECL_EXPORT
QIORingRequestOffsetFdBase *ritual_ZN26QIORingRequestOffsetFdBaseC1ERKS_(
    const QIORingRequestOffsetFdBase *other) {
  return new QIORingRequestOffsetFdBase(*other);
}

//  reads the data member qintptr QIORingRequestOffsetFdBase::fd
extern "C" Q_DECL_EXPORT
qintptr ritual_get_26QIORingRequestOffsetFdBase2fd(
    QIORingRequestOffsetFdBase *self) {
  return self->fd;
}

//  writes the data member qintptr QIORingRequestOffsetFdBase::fd
extern "C" Q_DECL_EXPORT
void ritual_set_26QIORingRequestOffsetFdBase2fd(
    QIORingRequestOffsetFdBase *self,
    qintptr value) {
  self->fd = value;
}

//  reads the data member quint64 QIORingRequestOffsetFdBase::offset
extern "C" Q_DECL_EXPORT
quint64 ritual_get_26QIORingRequestOffsetFdBase6offset(
    QIORingRequestOffsetFdBase *self) {
  return self->offset;
}

//  writes the data member quint64 QIORingRequestOffsetFdBase::offset
extern "C" Q_DECL_EXPORT
void ritual_set_26QIORingRequestOffsetFdBase6offset(
    QIORingRequestOffsetFdBase *self,
    quint64 value) {
  self->offset = value;
}

#endif  // (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))

//  the QMetaType of QIORingRequestOffsetFdBase, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIORingRequestOffsetFdBase() {
  return new QMetaType(QMetaType::fromType<QIORingRequestOffsetFdBase>());
}

#endif  // (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))
