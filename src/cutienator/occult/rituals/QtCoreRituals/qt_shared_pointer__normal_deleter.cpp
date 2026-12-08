//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qsharedpointer_impl.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if !defined(Q_QDOC)
#include <QtCore/qsharedpointer.h>
#include <QtCore/qmetatype.h>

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

//  QtSharedPointer::NormalDeleter::~NormalDeleter()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QtSharedPointer13NormalDeleterD1Ev(
    QtSharedPointer::NormalDeleter *self) {
  delete self;
}

//  the QMetaType of QtSharedPointer::NormalDeleter, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtSharedPointer_NormalDeleter() {
  return new QMetaType(QMetaType::fromType<QtSharedPointer::NormalDeleter>());
}

#endif  // !defined(Q_QDOC)
