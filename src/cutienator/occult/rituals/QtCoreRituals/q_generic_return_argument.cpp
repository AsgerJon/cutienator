//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#include <QtCore/qobjectdefs.h>
#include <QtCore/qmetatype.h>

//  QGenericReturnArgument::QGenericReturnArgument(const char *aName, void
//      *aData)
extern "C" Q_DECL_EXPORT
QGenericReturnArgument *ritual_ZN22QGenericReturnArgumentC1EPKcPv(
    const char *aName,
    void *aData) {
  return new QGenericReturnArgument(aName, aData);
}

//  QGenericReturnArgument::QGenericReturnArgument(const
//      QGenericReturnArgument &other)
extern "C" Q_DECL_EXPORT
QGenericReturnArgument *ritual_ZN22QGenericReturnArgumentC1ERKS_(
    const QGenericReturnArgument *other) {
  return new QGenericReturnArgument(*other);
}

//  QGenericReturnArgument::~QGenericReturnArgument()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGenericReturnArgumentD1Ev(QGenericReturnArgument *self) {
  delete self;
}

//  the QMetaType of QGenericReturnArgument, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGenericReturnArgument() {
  return new QMetaType(QMetaType::fromType<QGenericReturnArgument>());
}

#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
