//  Written by hand on 2026-11-25 from
//  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickfocusframe_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt builds QuickNativeStyle for macOS and Windows only, so the whole
//  file stands under that. Qt does not export the class, so only what
//  its header writes out is called. The default constructor and the
//  destructor are the implicit ones, written as 'new' and 'delete'
//  for Python to make and free it.
//  Not written: the static 'Invalid', which Qt's library does not
//  offer. No file of QtWidgets is included, as 'QStyle' would then
//  be ambiguous in the headers of this part.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickfocusframe_p.h>

//  QQuickFocusFrameDescription::QQuickFocusFrameDescription()
extern "C" Q_DECL_EXPORT
QQuickFocusFrameDescription *ritual_ZN27QQuickFocusFrameDescriptionC1Ev() {
  return new QQuickFocusFrameDescription();
}

//  QQuickFocusFrameDescription::~QQuickFocusFrameDescription()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickFocusFrameDescriptionD1Ev(
    QQuickFocusFrameDescription *self) {
  delete self;
}

//  bool QQuickFocusFrameDescription::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QQuickFocusFrameDescription7isValidEv(
    const QQuickFocusFrameDescription *self) {
  return self->isValid();
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/QtQuickNativeStyle>
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitem_p.h>

//  QQuickFocusFrameDescription::QQuickFocusFrameDescription(const
//      QQuickFocusFrameDescription &other)
extern "C" Q_DECL_EXPORT
QQuickFocusFrameDescription *ritual_ZN27QQuickFocusFrameDescriptionC1ERKS_(
    const QQuickFocusFrameDescription *other) {
  return new QQuickFocusFrameDescription(*other);
}

//  reads the data member QQuickItem * QQuickFocusFrameDescription::target
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_27QQuickFocusFrameDescription6target(
    QQuickFocusFrameDescription *self) {
  return self->target;
}

//  writes the data member QQuickItem * QQuickFocusFrameDescription::target
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickFocusFrameDescription6target(
    QQuickFocusFrameDescription *self,
    QQuickItem *value) {
  self->target = value;
}

//  reads the data member QQuickStyleMargins
//      QQuickFocusFrameDescription::margins
extern "C" Q_DECL_EXPORT
QQuickStyleMargins *ritual_get_27QQuickFocusFrameDescription7margins(
    QQuickFocusFrameDescription *self) {
  return &self->margins;
}

//  writes the data member QQuickStyleMargins
//      QQuickFocusFrameDescription::margins
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickFocusFrameDescription7margins(
    QQuickFocusFrameDescription *self,
    const QQuickStyleMargins *value) {
  self->margins = *value;
}

//  reads the data member const qreal QQuickFocusFrameDescription::radius
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QQuickFocusFrameDescription6radius(
    QQuickFocusFrameDescription *self) {
  return self->radius;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
