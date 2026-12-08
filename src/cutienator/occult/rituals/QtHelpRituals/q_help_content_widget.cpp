//  Written by dev_tooling.RitualGenerator from the records of
//  QtHelp/qhelpcontentwidget.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the include of
//  <QtTools/qttools-config.h> before the #if, as it defines
//  QT_CONFIG(fullqthelp).
//  Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-08 (Qt's public API alone): taken out, the
//  rituals of showLink, searchContentItem, the private constructor and the
//  private data member m_syncIndex, which Qt declares private.
#include <QtHelp/qhelp_global.h>
#include <QtTools/qttools-config.h>
#if QT_CONFIG(fullqthelp)
#include <QtHelp/QtHelp>
#include <QtHelp/qhelpcontentwidget.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qabstractitemmodel.h>

//  const QMetaObject *QHelpContentWidget::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QHelpContentWidget10metaObjectEv(
    const QHelpContentWidget *self) {
  return self->metaObject();
}

//  void *QHelpContentWidget::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QHelpContentWidget11qt_metacastEPKc(
    QHelpContentWidget *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  QString QHelpContentWidget::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QHelpContentWidget2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QHelpContentWidget::tr(s, c, n));
}

//  QModelIndex QHelpContentWidget::indexOf(const QUrl &link)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZN18QHelpContentWidget7indexOfERK4QUrl(
    QHelpContentWidget *self,
    const QUrl *link) {
  return new QModelIndex(self->indexOf(*link));
}

//  void QHelpContentWidget::linkActivated(const QUrl &link)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QHelpContentWidget13linkActivatedERK4QUrl(
    QHelpContentWidget *self,
    const QUrl *link) {
  self->linkActivated(*link);
}

#endif  // QT_CONFIG(fullqthelp)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(fullqthelp)

#endif  // QT_CONFIG(fullqthelp)
