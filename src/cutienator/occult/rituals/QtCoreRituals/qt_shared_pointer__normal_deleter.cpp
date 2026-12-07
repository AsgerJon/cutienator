//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qsharedpointer_impl.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if !defined(Q_QDOC)
#include <QtCore/qsharedpointer.h>

//  QtSharedPointer::NormalDeleter::~NormalDeleter()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QtSharedPointer13NormalDeleterD1Ev(
    QtSharedPointer::NormalDeleter *self) {
  delete self;
}

#endif  // !defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(Q_QDOC)

//  QtSharedPointer::NormalDeleter::NormalDeleter()
extern "C" Q_DECL_EXPORT
QtSharedPointer::NormalDeleter *ritual_ZN15QtSharedPointer13NormalDeleterC1Ev() {
  return new QtSharedPointer::NormalDeleter();
}

//  QtSharedPointer::NormalDeleter::NormalDeleter(const
//      QtSharedPointer::NormalDeleter &other)
extern "C" Q_DECL_EXPORT
QtSharedPointer::NormalDeleter *ritual_ZN15QtSharedPointer13NormalDeleterC1ERKS0_(
    const QtSharedPointer::NormalDeleter *other) {
  return new QtSharedPointer::NormalDeleter(*other);
}

#endif  // !defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(Q_QDOC)

//  the QMetaType of QtSharedPointer::NormalDeleter, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtSharedPointer_NormalDeleter() {
  return new QMetaType(QMetaType::fromType<QtSharedPointer::NormalDeleter>());
}

#endif  // !defined(Q_QDOC)
