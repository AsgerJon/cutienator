//  Written by dev_tooling.RitualGenerator from the records of QtQuickTemplat
//  es2/6.12.0/QtQuickTemplates2/private/qquickshortcutcontext_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickshortcutcontext_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QQuickShortcutContext::matcher(QObject *object, Qt::ShortcutContext
//      context)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQuickShortcutContext7matcherEP7QObjectN2Qt15ShortcutContextE(
    QObject *object,
    Qt::ShortcutContext context) {
  return QQuickShortcutContext::matcher(object, context);
}

//  QQuickShortcutContext::~QQuickShortcutContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickShortcutContextD1Ev(QQuickShortcutContext *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickShortcutContext::QQuickShortcutContext()
extern "C" Q_DECL_EXPORT
QQuickShortcutContext *ritual_ZN21QQuickShortcutContextC1Ev() {
  return new QQuickShortcutContext();
}

//  QQuickShortcutContext::QQuickShortcutContext(const QQuickShortcutContext
//      &other)
extern "C" Q_DECL_EXPORT
QQuickShortcutContext *ritual_ZN21QQuickShortcutContextC1ERKS_(
    const QQuickShortcutContext *other) {
  return new QQuickShortcutContext(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickShortcutContext, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickShortcutContext() {
  return new QMetaType(QMetaType::fromType<QQuickShortcutContext>());
}
