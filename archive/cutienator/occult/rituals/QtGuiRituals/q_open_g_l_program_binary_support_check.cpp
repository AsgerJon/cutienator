//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qopenglprogrambinarycache_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qopenglprogrambinarycache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOpenGLProgramBinarySupportCheck::QOpenGLProgramBinarySupportCheck(QOpenG
//      LContext *context)
extern "C" Q_DECL_EXPORT
QOpenGLProgramBinarySupportCheck *ritual_ZN32QOpenGLProgramBinarySupportCheckC1EP14QOpenGLContext(
    QOpenGLContext *context) {
  return new QOpenGLProgramBinarySupportCheck(context);
}

//  void QOpenGLProgramBinarySupportCheck::invalidateResource()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLProgramBinarySupportCheck18invalidateResourceEv(
    QOpenGLProgramBinarySupportCheck *self) {
  self->invalidateResource();
}

//  void QOpenGLProgramBinarySupportCheck::freeResource(QOpenGLContext *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QOpenGLProgramBinarySupportCheck12freeResourceEP14QOpenGLContext(
    QOpenGLProgramBinarySupportCheck *self,
    QOpenGLContext *a0) {
  self->freeResource(a0);
}

//  bool QOpenGLProgramBinarySupportCheck::isSupported() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK32QOpenGLProgramBinarySupportCheck11isSupportedEv(
    const QOpenGLProgramBinarySupportCheck *self) {
  return self->isSupported();
}

//  void QOpenGLProgramBinarySupportCheck::invalidateResource()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN32QOpenGLProgramBinarySupportCheck18invalidateResourceEv(
    QOpenGLProgramBinarySupportCheck *self) {
  self->QOpenGLProgramBinarySupportCheck::invalidateResource();
}

//  void QOpenGLProgramBinarySupportCheck::freeResource(QOpenGLContext *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN32QOpenGLProgramBinarySupportCheck12freeResourceEP14QOpenGLContext(
    QOpenGLProgramBinarySupportCheck *self,
    QOpenGLContext *a0) {
  self->QOpenGLProgramBinarySupportCheck::freeResource(a0);
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  reads the data member bool QOpenGLProgramBinarySupportCheck::m_supported
extern "C" Q_DECL_EXPORT
bool ritual_get_32QOpenGLProgramBinarySupportCheck11m_supported(
    QOpenGLProgramBinarySupportCheck *self) {
  return self->m_supported;
}

//  writes the data member bool QOpenGLProgramBinarySupportCheck::m_supported
extern "C" Q_DECL_EXPORT
void ritual_set_32QOpenGLProgramBinarySupportCheck11m_supported(
    QOpenGLProgramBinarySupportCheck *self,
    bool value) {
  self->m_supported = value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QOpenGLProgramBinarySupportCheck, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLProgramBinarySupportCheck() {
  return new QMetaType(QMetaType::fromType<QOpenGLProgramBinarySupportCheck>());
}

#endif  // QT_CONFIG(opengl)
