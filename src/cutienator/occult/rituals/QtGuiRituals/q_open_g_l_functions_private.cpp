//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qopenglfunctions.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_OPENGL)
#include <QtGui/qopenglfunctions.h>
#include <QtCore/qmetatype.h>

//  QOpenGLFunctionsPrivate::QOpenGLFunctionsPrivate(const
//      QOpenGLFunctionsPrivate &other)
extern "C" Q_DECL_EXPORT
QOpenGLFunctionsPrivate *ritual_ZN23QOpenGLFunctionsPrivateC1ERKS_(
    const QOpenGLFunctionsPrivate *other) {
  return new QOpenGLFunctionsPrivate(*other);
}

//  QOpenGLFunctionsPrivate::~QOpenGLFunctionsPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QOpenGLFunctionsPrivateD1Ev(QOpenGLFunctionsPrivate *self) {
  delete self;
}

//  the QMetaType of QOpenGLFunctionsPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLFunctionsPrivate() {
  return new QMetaType(QMetaType::fromType<QOpenGLFunctionsPrivate>());
}

#endif  // !defined(QT_NO_OPENGL)
