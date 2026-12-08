//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmlsasourcelocation_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmlsasourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/qqmlsasourcelocation.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  const QQmlJS::SourceLocation
//      &QQmlSA::SourceLocationPrivate::sourceLocation(const
//      QQmlSA::SourceLocation &sourceLocation)
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZN6QQmlSA21SourceLocationPrivate14sourceLocationERKNS_14SourceLocationE(
    const QQmlSA::SourceLocation *sourceLocation) {
  return new QQmlJS::SourceLocation(
      QQmlSA::SourceLocationPrivate::sourceLocation(
          *sourceLocation));
}

//  QQmlSA::SourceLocation
//      QQmlSA::SourceLocationPrivate::createQQmlSASourceLocation(const
//      QQmlJS::SourceLocation &jsLocation)
extern "C" Q_DECL_EXPORT
QQmlSA::SourceLocation *ritual_ZN6QQmlSA21SourceLocationPrivate26createQQmlSASourceLocationERKN6QQmlJS14SourceLocationE(
    const QQmlJS::SourceLocation *jsLocation) {
  return new QQmlSA::SourceLocation(
      QQmlSA::SourceLocationPrivate::createQQmlSASourceLocation(
          *jsLocation));
}

//  qsizetype QQmlSA::SourceLocationPrivate::sizeOfSourceLocation()
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN6QQmlSA21SourceLocationPrivate20sizeOfSourceLocationEv() {
  return QQmlSA::SourceLocationPrivate::sizeOfSourceLocation();
}

//  QQmlSA::SourceLocationPrivate::~SourceLocationPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlSA21SourceLocationPrivateD1Ev(
    QQmlSA::SourceLocationPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlSA::SourceLocationPrivate::SourceLocationPrivate()
extern "C" Q_DECL_EXPORT
QQmlSA::SourceLocationPrivate *ritual_ZN6QQmlSA21SourceLocationPrivateC1Ev() {
  return new QQmlSA::SourceLocationPrivate();
}

//  QQmlSA::SourceLocationPrivate::SourceLocationPrivate(const
//      QQmlSA::SourceLocationPrivate &other)
extern "C" Q_DECL_EXPORT
QQmlSA::SourceLocationPrivate *ritual_ZN6QQmlSA21SourceLocationPrivateC1ERKS0_(
    const QQmlSA::SourceLocationPrivate *other) {
  return new QQmlSA::SourceLocationPrivate(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlSA::SourceLocationPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSA_SourceLocationPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlSA::SourceLocationPrivate>());
}
