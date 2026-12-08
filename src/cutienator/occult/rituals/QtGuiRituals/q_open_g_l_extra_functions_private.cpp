//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qopenglextrafunctions.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_OPENGL)
#include <QtGui/qopenglextrafunctions.h>
#include <QtCore/qmetatype.h>

//  QOpenGLExtraFunctionsPrivate::QOpenGLExtraFunctionsPrivate(const
//      QOpenGLExtraFunctionsPrivate &other)
extern "C" Q_DECL_EXPORT
QOpenGLExtraFunctionsPrivate *ritual_ZN28QOpenGLExtraFunctionsPrivateC1ERKS_(
    const QOpenGLExtraFunctionsPrivate *other) {
  return new QOpenGLExtraFunctionsPrivate(*other);
}

//  QOpenGLExtraFunctionsPrivate::~QOpenGLExtraFunctionsPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QOpenGLExtraFunctionsPrivateD1Ev(
    QOpenGLExtraFunctionsPrivate *self) {
  delete self;
}

//  the QMetaType of QOpenGLExtraFunctionsPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLExtraFunctionsPrivate() {
  return new QMetaType(QMetaType::fromType<QOpenGLExtraFunctionsPrivate>());
}

#endif  // !defined(QT_NO_OPENGL)
