//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstylefactory.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstylefactory.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QStringList QStyleFactory::keys()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN13QStyleFactory4keysEv() {
  return new QList<QString>(QStyleFactory::keys());
}

//  QStyle *QStyleFactory::create(const QString &a0)
extern "C" Q_DECL_EXPORT
QStyle *ritual_ZN13QStyleFactory6createERK7QString(const QString *a0) {
  return QStyleFactory::create(*a0);
}

//  QStyleFactory::~QStyleFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStyleFactoryD1Ev(QStyleFactory *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QStyleFactory::QStyleFactory()
extern "C" Q_DECL_EXPORT
QStyleFactory *ritual_ZN13QStyleFactoryC1Ev() {
  return new QStyleFactory();
}

//  QStyleFactory::QStyleFactory(const QStyleFactory &other)
extern "C" Q_DECL_EXPORT
QStyleFactory *ritual_ZN13QStyleFactoryC1ERKS_(const QStyleFactory *other) {
  return new QStyleFactory(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleFactory, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleFactory() {
  return new QMetaType(QMetaType::fromType<QStyleFactory>());
}
