//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qstringconverter_base.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0) && !defined(Q_QDOC) && !defined(QT_BOOTSTRAPPED)
#include <QtCore/qstringconverter.h>

//  QStringConverterBase::QStringConverterBase()
extern "C" Q_DECL_EXPORT
QStringConverterBase *ritual_ZN20QStringConverterBaseC1Ev() {
  return new QStringConverterBase();
}

//  QStringConverterBase::~QStringConverterBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QStringConverterBaseD1Ev(QStringConverterBase *self) {
  delete self;
}

//  QStringConverterBase::QStringConverterBase(QStringConverterBase &&a0)
extern "C" Q_DECL_EXPORT
QStringConverterBase *ritual_ZN20QStringConverterBaseC1EOS_(
    QStringConverterBase *a0) {
  return new QStringConverterBase(std::move(*a0));
}

//  QStringConverterBase
//      &QStringConverterBase::operator=(QStringConverterBase &&a0)
extern "C" Q_DECL_EXPORT
QStringConverterBase *ritual_ZN20QStringConverterBaseaSEOS_(
    QStringConverterBase *self,
    QStringConverterBase *a0) {
  return &(self->operator=(std::move(*a0)));
}

#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0) && !defined(Q_QDOC) && !defined(QT_BOOTSTRAPPED)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0) && !defined(Q_QDOC) && !defined(QT_BOOTSTRAPPED)

//  the QMetaType of QStringConverterBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStringConverterBase() {
  return new QMetaType(QMetaType::fromType<QStringConverterBase>());
}

#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0) && !defined(Q_QDOC) && !defined(QT_BOOTSTRAPPED)
