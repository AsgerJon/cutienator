//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebEngineCore/qwebenginefindtextresult.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtWebEngineCore/qwebenginefindtextresult.h>

//  int QWebEngineFindTextResult::numberOfMatches() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QWebEngineFindTextResult15numberOfMatchesEv(
    const QWebEngineFindTextResult *self) {
  return self->numberOfMatches();
}

//  int QWebEngineFindTextResult::activeMatch() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QWebEngineFindTextResult11activeMatchEv(
    const QWebEngineFindTextResult *self) {
  return self->activeMatch();
}

//  QWebEngineFindTextResult::QWebEngineFindTextResult()
extern "C" Q_DECL_EXPORT
QWebEngineFindTextResult *ritual_ZN24QWebEngineFindTextResultC1Ev() {
  return new QWebEngineFindTextResult();
}

//  QWebEngineFindTextResult::QWebEngineFindTextResult(const
//      QWebEngineFindTextResult &other)
extern "C" Q_DECL_EXPORT
QWebEngineFindTextResult *ritual_ZN24QWebEngineFindTextResultC1ERKS_(
    const QWebEngineFindTextResult *other) {
  return new QWebEngineFindTextResult(*other);
}

//  QWebEngineFindTextResult &QWebEngineFindTextResult::operator=(const
//      QWebEngineFindTextResult &other)
extern "C" Q_DECL_EXPORT
QWebEngineFindTextResult *ritual_ZN24QWebEngineFindTextResultaSERKS_(
    QWebEngineFindTextResult *self,
    const QWebEngineFindTextResult *other) {
  return &(self->operator=(*other));
}

//  QWebEngineFindTextResult::~QWebEngineFindTextResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QWebEngineFindTextResultD1Ev(
    QWebEngineFindTextResult *self) {
  delete self;
}

//  QWebEngineFindTextResult::QWebEngineFindTextResult(int numberOfMatches,
//      int activeMatch)
extern "C" Q_DECL_EXPORT
QWebEngineFindTextResult *ritual_ZN24QWebEngineFindTextResultC1Eii(
    int numberOfMatches,
    int activeMatch) {
  return new QWebEngineFindTextResult(numberOfMatches, activeMatch);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebEngineFindTextResult, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineFindTextResult() {
  return new QMetaType(QMetaType::fromType<QWebEngineFindTextResult>());
}

//  the meta-object moc wrote for QWebEngineFindTextResult, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWebEngineFindTextResult() {
  return &QWebEngineFindTextResult::staticMetaObject;
}
