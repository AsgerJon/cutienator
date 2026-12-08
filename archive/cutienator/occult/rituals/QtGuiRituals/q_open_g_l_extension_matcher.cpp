//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qopengl_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qopengl_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/QSet>
#include <QtCore/QByteArray>

//  QOpenGLExtensionMatcher::QOpenGLExtensionMatcher()
extern "C" Q_DECL_EXPORT
QOpenGLExtensionMatcher *ritual_ZN23QOpenGLExtensionMatcherC1Ev() {
  return new QOpenGLExtensionMatcher();
}

//  bool QOpenGLExtensionMatcher::match(const QByteArray &extension) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QOpenGLExtensionMatcher5matchERK10QByteArray(
    const QOpenGLExtensionMatcher *self,
    const QByteArray *extension) {
  return self->match(*extension);
}

//  QSet<QByteArray> QOpenGLExtensionMatcher::extensions() const
extern "C" Q_DECL_EXPORT
QSet<QByteArray> *ritual_ZNK23QOpenGLExtensionMatcher10extensionsEv(
    const QOpenGLExtensionMatcher *self) {
  return new QSet<QByteArray>(self->extensions());
}

//  QOpenGLExtensionMatcher::~QOpenGLExtensionMatcher()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QOpenGLExtensionMatcherD1Ev(QOpenGLExtensionMatcher *self) {
  delete self;
}

//  a QSet<QByteArray> a ritual of QOpenGLExtensionMatcher gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QOpenGLExtensionMatcher__QSet_QByteArray(
    QSet<QByteArray> *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  QOpenGLExtensionMatcher::QOpenGLExtensionMatcher(const
//      QOpenGLExtensionMatcher &other)
extern "C" Q_DECL_EXPORT
QOpenGLExtensionMatcher *ritual_ZN23QOpenGLExtensionMatcherC1ERKS_(
    const QOpenGLExtensionMatcher *other) {
  return new QOpenGLExtensionMatcher(*other);
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

#if QT_CONFIG(opengl)

//  reads the data member QSet<QByteArray>
//      QOpenGLExtensionMatcher::m_extensions
extern "C" Q_DECL_EXPORT
QSet<QByteArray> *ritual_get_23QOpenGLExtensionMatcher12m_extensions(
    QOpenGLExtensionMatcher *self) {
  return &self->m_extensions;
}

//  writes the data member QSet<QByteArray>
//      QOpenGLExtensionMatcher::m_extensions
extern "C" Q_DECL_EXPORT
void ritual_set_23QOpenGLExtensionMatcher12m_extensions(
    QOpenGLExtensionMatcher *self,
    const QSet<QByteArray> *value) {
  self->m_extensions = *value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QOpenGLExtensionMatcher, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLExtensionMatcher() {
  return new QMetaType(QMetaType::fromType<QOpenGLExtensionMatcher>());
}

#endif  // QT_CONFIG(opengl)
