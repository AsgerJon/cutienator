//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformfontdatabase.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformfontdatabase.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>

//  QSupportedWritingSystems::QSupportedWritingSystems()
extern "C" Q_DECL_EXPORT
QSupportedWritingSystems *ritual_ZN24QSupportedWritingSystemsC1Ev() {
  return new QSupportedWritingSystems();
}

//  QSupportedWritingSystems::QSupportedWritingSystems(const
//      QSupportedWritingSystems &other)
extern "C" Q_DECL_EXPORT
QSupportedWritingSystems *ritual_ZN24QSupportedWritingSystemsC1ERKS_(
    const QSupportedWritingSystems *other) {
  return new QSupportedWritingSystems(*other);
}

//  QSupportedWritingSystems &QSupportedWritingSystems::operator=(const
//      QSupportedWritingSystems &other)
extern "C" Q_DECL_EXPORT
QSupportedWritingSystems *ritual_ZN24QSupportedWritingSystemsaSERKS_(
    QSupportedWritingSystems *self,
    const QSupportedWritingSystems *other) {
  return &(self->operator=(*other));
}

//  QSupportedWritingSystems::~QSupportedWritingSystems()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSupportedWritingSystemsD1Ev(
    QSupportedWritingSystems *self) {
  delete self;
}

//  void QSupportedWritingSystems::setSupported(QFontDatabase::WritingSystem
//      a0, bool supported)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSupportedWritingSystems12setSupportedEN13QFontDatabase13WritingSystemEb(
    QSupportedWritingSystems *self,
    QFontDatabase::WritingSystem a0,
    bool supported) {
  self->setSupported(a0, supported);
}

//  bool QSupportedWritingSystems::supported(QFontDatabase::WritingSystem a0)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QSupportedWritingSystems9supportedEN13QFontDatabase13WritingSystemE(
    const QSupportedWritingSystems *self,
    QFontDatabase::WritingSystem a0) {
  return self->supported(a0);
}

//  void QSupportedWritingSystems::detach()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSupportedWritingSystems6detachEv(
    QSupportedWritingSystems *self) {
  self->detach();
}

//  bool operator==(const QSupportedWritingSystems &a0, const
//      QSupportedWritingSystems &a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK24QSupportedWritingSystemsS1_(
    const QSupportedWritingSystems *a0,
    const QSupportedWritingSystems *a1) {
  return operator==(*a0, *a1);
}

//  bool operator!=(const QSupportedWritingSystems &a0, const
//      QSupportedWritingSystems &a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK24QSupportedWritingSystemsS1_(
    const QSupportedWritingSystems *a0,
    const QSupportedWritingSystems *a1) {
  return operator!=(*a0, *a1);
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug a0, const QSupportedWritingSystems &a1)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK24QSupportedWritingSystems(
    const QDebug *a0,
    const QSupportedWritingSystems *a1) {
  return new QDebug(operator<<(*a0, *a1));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QWritingSystemsPrivate *
//      QSupportedWritingSystems::d
extern "C" Q_DECL_EXPORT
QWritingSystemsPrivate *ritual_get_24QSupportedWritingSystems1d(
    QSupportedWritingSystems *self) {
  return self->d;
}

//  writes the data member QWritingSystemsPrivate *
//      QSupportedWritingSystems::d
extern "C" Q_DECL_EXPORT
void ritual_set_24QSupportedWritingSystems1d(
    QSupportedWritingSystems *self,
    QWritingSystemsPrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSupportedWritingSystems, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSupportedWritingSystems() {
  return new QMetaType(QMetaType::fromType<QSupportedWritingSystems>());
}
