//  Written by dev_tooling.RitualGenerator from the records of
//  QtHelp/qhelpindexwidget.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the include of
//  <QtTools/qttools-config.h> before the #if, as it defines
//  QT_CONFIG(fullqthelp).
//  Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-08 (Qt's public API alone): taken out, the
//  rituals of insertIndices, of the private constructor and destructor and of
//  the private data member d, which Qt declares private.
//  Edited by hand on 2026-12-26 (the ledger's P347): the method list.
#include <QtCore/qmetaobject.h>
#include <QtHelp/qhelp_global.h>
#include <QtTools/qttools-config.h>
#if QT_CONFIG(fullqthelp)
#include <QtHelp/QtHelp>
#include <QtHelp/qhelpindexwidget.h>
#include <QtCore/qstring.h>
#include <QtCore/qabstractitemmodel.h>

//  const QMetaObject *QHelpIndexModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QHelpIndexModel10metaObjectEv(
    const QHelpIndexModel *self) {
  return self->metaObject();
}

//  void *QHelpIndexModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QHelpIndexModel11qt_metacastEPKc(
    QHelpIndexModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  QString QHelpIndexModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QHelpIndexModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QHelpIndexModel::tr(s, c, n));
}

//  void QHelpIndexModel::createIndexForCurrentFilter()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHelpIndexModel27createIndexForCurrentFilterEv(
    QHelpIndexModel *self) {
  self->createIndexForCurrentFilter();
}

//  void QHelpIndexModel::createIndex(const QString &customFilterName)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHelpIndexModel11createIndexERK7QString(
    QHelpIndexModel *self,
    const QString *customFilterName) {
  self->createIndex(*customFilterName);
}

//  QModelIndex QHelpIndexModel::filter(const QString &filter, const QString
//      &wildcard)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZN15QHelpIndexModel6filterERK7QStringS2_(
    QHelpIndexModel *self,
    const QString *filter,
    const QString *wildcard) {
  return new QModelIndex(self->filter(*filter, *wildcard));
}

//  bool QHelpIndexModel::isCreatingIndex() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QHelpIndexModel15isCreatingIndexEv(
    const QHelpIndexModel *self) {
  return self->isCreatingIndex();
}

//  QHelpEngineCore *QHelpIndexModel::helpEngine() const
extern "C" Q_DECL_EXPORT
QHelpEngineCore *ritual_ZNK15QHelpIndexModel10helpEngineEv(
    const QHelpIndexModel *self) {
  return self->helpEngine();
}

//  void QHelpIndexModel::indexCreationStarted()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHelpIndexModel20indexCreationStartedEv(
    QHelpIndexModel *self) {
  self->indexCreationStarted();
}

//  void QHelpIndexModel::indexCreated()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QHelpIndexModel12indexCreatedEv(QHelpIndexModel *self) {
  self->indexCreated();
}

#endif  // QT_CONFIG(fullqthelp)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(fullqthelp)

//  the method list moc wrote for QHelpIndexModel, for
//      'QMetaMethod.fromSignal' and 'QMetaObject.staticMetaObject'. By hand on
//      2026-12-26 (the ledger's P347): RitualGenerator writes it only where
//      Python can make an object of the class.
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QHelpIndexModel() {
  return &QHelpIndexModel::staticMetaObject;
}

#endif  // QT_CONFIG(fullqthelp)
