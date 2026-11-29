//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#include <QtCore/qobjectdefs.h>

//  QGenericReturnArgument::QGenericReturnArgument(const char *aName, void
//      *aData)
extern "C" Q_DECL_EXPORT
QGenericReturnArgument *ritual_ZN22QGenericReturnArgumentC1EPKcPv(
    const char *aName,
    void *aData) {
  return new QGenericReturnArgument(aName, aData);
}

//  QGenericReturnArgument::~QGenericReturnArgument()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGenericReturnArgumentD1Ev(QGenericReturnArgument *self) {
  delete self;
}

#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  QGenericReturnArgument::QGenericReturnArgument(const
//      QGenericReturnArgument &other)
extern "C" Q_DECL_EXPORT
QGenericReturnArgument *ritual_ZN22QGenericReturnArgumentC1ERKS_(
    const QGenericReturnArgument *other) {
  return new QGenericReturnArgument(*other);
}

#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
