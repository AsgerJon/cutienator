//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#include <QtOpenGL/qopenglversionfunctions.h>
#include <QtCore/qmetatype.h>

//  QOpenGLVersionStatus::QOpenGLVersionStatus()
extern "C" Q_DECL_EXPORT
QOpenGLVersionStatus *ritual_ZN20QOpenGLVersionStatusC1Ev() {
  return new QOpenGLVersionStatus();
}

//  QOpenGLVersionStatus::QOpenGLVersionStatus(int majorVersion, int
//      minorVersion, QOpenGLVersionStatus::OpenGLStatus functionStatus)
extern "C" Q_DECL_EXPORT
QOpenGLVersionStatus *ritual_ZN20QOpenGLVersionStatusC1EiiNS_12OpenGLStatusE(
    int majorVersion,
    int minorVersion,
    QOpenGLVersionStatus::OpenGLStatus functionStatus) {
  return new QOpenGLVersionStatus(
      majorVersion,
      minorVersion,
      functionStatus);
}

//  bool operator==(const QOpenGLVersionStatus &lhs, const
//      QOpenGLVersionStatus &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK20QOpenGLVersionStatusS1_(
    const QOpenGLVersionStatus *lhs,
    const QOpenGLVersionStatus *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QOpenGLVersionStatus &lhs, const
//      QOpenGLVersionStatus &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK20QOpenGLVersionStatusS1_(
    const QOpenGLVersionStatus *lhs,
    const QOpenGLVersionStatus *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QOpenGLVersionStatus::QOpenGLVersionStatus(const QOpenGLVersionStatus
//      &other)
extern "C" Q_DECL_EXPORT
QOpenGLVersionStatus *ritual_ZN20QOpenGLVersionStatusC1ERKS_(
    const QOpenGLVersionStatus *other) {
  return new QOpenGLVersionStatus(*other);
}

//  QOpenGLVersionStatus::~QOpenGLVersionStatus()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QOpenGLVersionStatusD1Ev(QOpenGLVersionStatus *self) {
  delete self;
}

//  reads the data member OpenGLStatus QOpenGLVersionStatus::status
extern "C" Q_DECL_EXPORT
QOpenGLVersionStatus::OpenGLStatus ritual_get_20QOpenGLVersionStatus6status(
    QOpenGLVersionStatus *self) {
  return self->status;
}

//  writes the data member OpenGLStatus QOpenGLVersionStatus::status
extern "C" Q_DECL_EXPORT
void ritual_set_20QOpenGLVersionStatus6status(
    QOpenGLVersionStatus *self,
    QOpenGLVersionStatus::OpenGLStatus value) {
  self->status = value;
}

//  the QMetaType of QOpenGLVersionStatus, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLVersionStatus() {
  return new QMetaType(QMetaType::fromType<QOpenGLVersionStatus>());
}

#endif  // !defined(QT_NO_OPENGL)
