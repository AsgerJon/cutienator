//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstylefactory.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstylefactory.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>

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

//  QStyleFactory::~QStyleFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStyleFactoryD1Ev(QStyleFactory *self) {
  delete self;
}

//  the QMetaType of QStyleFactory, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleFactory() {
  return new QMetaType(QMetaType::fromType<QStyleFactory>());
}
