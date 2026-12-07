//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qsharedpointer_impl.h, Qt 6.12.0. Edited by hand on 2026-11-25:
//  added by hand, instances of templates of the class: 1. Kept as it is when
//  the generator runs again. Edited by hand on 2026-12-06:
//  ritual_cute_weak_pointer_of and ritual_cute_weak_pointer_drop, for
//  QtPrivate.EnableInternalData.internalData.
#include <QtCore/qglobal.h>
#if !defined(Q_QDOC)
#include <QtCore/qsharedpointer.h>
#include <QtCore/qobject.h>

//  QtPrivate::EnableInternalData::~EnableInternalData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate18EnableInternalDataD1Ev(
    QtPrivate::EnableInternalData *self) {
  delete self;
}

//  static QObject
//      *QtPrivate::EnableInternalData::internalData<QObject>(const
//      QWeakPointer<QObject> &p)
extern "C" Q_DECL_EXPORT
QObject * ritual_ZN9QtPrivate18EnableInternalData12internalDataI7QObjectEEPT_RK12QWeakPointerIS3_E(
    const QWeakPointer<QObject> *p) {
  return QtPrivate::EnableInternalData::internalData<QObject>(*p);
}

//  Added by hand on 2026-12-06, for
//  QtPrivate.EnableInternalData.internalData: makes the
//  QWeakPointer<QObject> to a QObject, as Qt's QPointer makes its own
//  ('QPointer(T *p) : wp(p, true)'), for the ritual above to read. No
//  object gives a pointer to nothing. Python removes it after the call, by
//  the ritual below.
extern "C" Q_DECL_EXPORT
QWeakPointer<QObject> *ritual_cute_weak_pointer_of(QObject *object) {
  return new QWeakPointer<QObject>(object, true);
}

//  Added by hand on 2026-12-06: removes a QWeakPointer<QObject> that
//  'ritual_cute_weak_pointer_of' made. The QObject stays.
extern "C" Q_DECL_EXPORT
void ritual_cute_weak_pointer_drop(QWeakPointer<QObject> *weak) {
  delete weak;
}

#endif  // !defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(Q_QDOC)

//  QtPrivate::EnableInternalData::EnableInternalData()
extern "C" Q_DECL_EXPORT
QtPrivate::EnableInternalData *ritual_ZN9QtPrivate18EnableInternalDataC1Ev() {
  return new QtPrivate::EnableInternalData();
}

//  QtPrivate::EnableInternalData::EnableInternalData(const
//      QtPrivate::EnableInternalData &other)
extern "C" Q_DECL_EXPORT
QtPrivate::EnableInternalData *ritual_ZN9QtPrivate18EnableInternalDataC1ERKS0_(
    const QtPrivate::EnableInternalData *other) {
  return new QtPrivate::EnableInternalData(*other);
}

#endif  // !defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(Q_QDOC)

//  the QMetaType of QtPrivate::EnableInternalData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_EnableInternalData() {
  return new QMetaType(QMetaType::fromType<QtPrivate::EnableInternalData>());
}

#endif  // !defined(Q_QDOC)
