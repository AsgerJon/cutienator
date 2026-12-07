//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qopenglcontext_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qopenglcontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOpenGLContextVersionFunctionHelper::~QOpenGLContextVersionFunctionHelper
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QOpenGLContextVersionFunctionHelperD1Ev(
    QOpenGLContextVersionFunctionHelper *self) {
  delete self;
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)

//  QOpenGLContextVersionFunctionHelper::QOpenGLContextVersionFunctionHelper(
//      )
extern "C" Q_DECL_EXPORT
QOpenGLContextVersionFunctionHelper *ritual_ZN35QOpenGLContextVersionFunctionHelperC1Ev() {
  return new QOpenGLContextVersionFunctionHelper();
}

//  QOpenGLContextVersionFunctionHelper::QOpenGLContextVersionFunctionHelper(
//      const QOpenGLContextVersionFunctionHelper &other)
extern "C" Q_DECL_EXPORT
QOpenGLContextVersionFunctionHelper *ritual_ZN35QOpenGLContextVersionFunctionHelperC1ERKS_(
    const QOpenGLContextVersionFunctionHelper *other) {
  return new QOpenGLContextVersionFunctionHelper(*other);
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)

//  the QMetaType of QOpenGLContextVersionFunctionHelper, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLContextVersionFunctionHelper() {
  return new QMetaType(QMetaType::fromType<QOpenGLContextVersionFunctionHelper>());
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)
