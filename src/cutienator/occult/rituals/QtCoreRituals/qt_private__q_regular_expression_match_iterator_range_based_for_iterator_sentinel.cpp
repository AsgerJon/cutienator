//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qregularexpression.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(regularexpression)
#if QT_CONFIG(regularexpression)
#include <QtCore/qregularexpression.h>

//  QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel::
//      ~QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate60QRegularExpressionMatchIteratorRangeBasedForIteratorSentinelD1Ev(
    QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel *self) {
  delete self;
}

#endif  // QT_CONFIG(regularexpression)
#endif  // QT_CONFIG(regularexpression)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(regularexpression)
#if QT_CONFIG(regularexpression)

//  QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel::
//      QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel()
extern "C" Q_DECL_EXPORT
QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel *ritual_ZN9QtPrivate60QRegularExpressionMatchIteratorRangeBasedForIteratorSentinelC1Ev() {
  return new QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel();
}

//  QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel::
//      QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel(const Qt
//      Private::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel
//      &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel *ritual_ZN9QtPrivate60QRegularExpressionMatchIteratorRangeBasedForIteratorSentinelC1ERKS0_(
    const QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel *other) {
  return new QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel(
      *other);
}

#endif  // QT_CONFIG(regularexpression)
#endif  // QT_CONFIG(regularexpression)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(regularexpression)
#if QT_CONFIG(regularexpression)

//  the QMetaType of
//      QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentin
//      el, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel() {
  return new QMetaType(QMetaType::fromType<QtPrivate::QRegularExpressionMatchIteratorRangeBasedForIteratorSentinel>());
}

#endif  // QT_CONFIG(regularexpression)
#endif  // QT_CONFIG(regularexpression)
