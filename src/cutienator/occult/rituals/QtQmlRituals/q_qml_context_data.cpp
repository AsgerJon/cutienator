//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlcontextdata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlcontextdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4identifierhash_p.h>
#include <QtQml/private/qv4identifiertable_p.h>
#include <QtQml/private/qv4string_p.h>
#include <QtQml/private/qv4identifierhashdata_p.h>
#include <QtQml/private/qprimefornumbits_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/jsruntime/qv4identifierhash.cpp, line 120, as _ZN3QV414IdentifierHashD1Ev
inline QV4::IdentifierHash::~IdentifierHash()
{
    if (d && !d->refCount.deref())
        delete d;
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4identifierhash.cpp, line 89, as _ZNK3QV414IdentifierHash13reverseLookupEi
namespace QV4 {
inline PropertyKey IdentifierHash::reverseLookup(int value) const
{
    IdentifierHashEntry *e = d->entries;
    IdentifierHashEntry *end = e + d->alloc;
    while (e < end) {
        if (e->identifier.isValid() && e->value == value)
            return e->identifier;
        ++e;
    }
    return PropertyKey::invalid();
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4identifierhash.cpp, line 21, as _ZN3QV414IdentifierHash8addEntryENS_11PropertyKeyEi
namespace QV4 {
inline void IdentifierHash::addEntry(PropertyKey identifier, int value)
{
    Q_ASSERT(identifier.isStringOrSymbol());

    // fill up to max 50%
    bool grow = (d->alloc <= d->size*2);

    if (grow) {
        ++d->numBits;
        int newAlloc = qPrimeForNumBits(d->numBits);
        IdentifierHashEntry *newEntries = (IdentifierHashEntry *)malloc(newAlloc * sizeof(IdentifierHashEntry));
        memset(newEntries, 0, newAlloc*sizeof(IdentifierHashEntry));
        for (int i = 0; i < d->alloc; ++i) {
            const IdentifierHashEntry &e = d->entries[i];
            if (!e.identifier.isValid())
                continue;
            uint idx = e.identifier.id() % newAlloc;
            while (newEntries[idx].identifier.isValid()) {
                ++idx;
                idx %= newAlloc;
            }
            newEntries[idx] = e;
        }
        free(d->entries);
        d->entries = newEntries;
        d->alloc = newAlloc;
    }

    uint idx = identifier.id() % d->alloc;
    while (d->entries[idx].identifier.isValid()) {
        Q_ASSERT(d->entries[idx].identifier != identifier);
        ++idx;
        idx %= d->alloc;
    }
    d->entries[idx].identifier = identifier;
    ++d->size;
    (d->entries + idx)->value = value;
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4identifierhash.cpp, line 77, as _ZNK3QV414IdentifierHash12toIdentifierERK7QString
namespace QV4 {
inline PropertyKey IdentifierHash::toIdentifier(const QString &str) const
{
    Q_ASSERT(d);
    return d->identifierTable->asPropertyKey(str, IdentifierTable::ForceConversionToId);
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4identifierhash.cpp, line 60, as _ZNK3QV414IdentifierHash6lookupENS_11PropertyKeyE
namespace QV4 {
inline int IdentifierHash::lookup(PropertyKey identifier) const
{
    if (!d || !identifier.isStringOrSymbol())
        return -1;
    Q_ASSERT(d->entries);

    uint idx = identifier.id() % d->alloc;
    while (1) {
        if (!d->entries[idx].identifier.isValid())
            return -1;
        if (d->entries[idx].identifier == identifier)
            return (d->entries + idx)->value;
        ++idx;
        idx %= d->alloc;
    }
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4identifierhash.cpp, line 83, as _ZNK3QV414IdentifierHash12toIdentifierEPNS_4Heap6StringE
namespace QV4 {
inline PropertyKey IdentifierHash::toIdentifier(Heap::String *str) const
{
    Q_ASSERT(d);
    return d->identifierTable->asPropertyKey(str);
}
}  // namespace QV4
//  -----------------------------------------------------------------------

//  QQmlRefPointer<QQmlContextData> QQmlContextData::createRefCounted(const
//      QQmlRefPointer<QQmlContextData> &parent)
extern "C" Q_DECL_EXPORT
QQmlRefPointer<QQmlContextData> *ritual_ZN15QQmlContextData16createRefCountedERK14QQmlRefPointerIS_E(
    const QQmlRefPointer<QQmlContextData> *parent) {
  return new QQmlRefPointer<QQmlContextData>(
      QQmlContextData::createRefCounted(
          *parent));
}

//  QQmlRefPointer<QQmlContextData> QQmlContextData::createChild(const
//      QQmlRefPointer<QQmlContextData> &parent)
extern "C" Q_DECL_EXPORT
QQmlRefPointer<QQmlContextData> *ritual_ZN15QQmlContextData11createChildERK14QQmlRefPointerIS_E(
    const QQmlRefPointer<QQmlContextData> *parent) {
  return new QQmlRefPointer<QQmlContextData>(
      QQmlContextData::createChild(
          *parent));
}

//  void QQmlContextData::addref() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QQmlContextData6addrefEv(const QQmlContextData *self) {
  self->addref();
}

//  void QQmlContextData::release() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QQmlContextData7releaseEv(const QQmlContextData *self) {
  self->release();
}

//  int QQmlContextData::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QQmlContextData5countEv(const QQmlContextData *self) {
  return self->count();
}

//  int QQmlContextData::refCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QQmlContextData8refCountEv(const QQmlContextData *self) {
  return self->refCount();
}

//  QQmlRefPointer<QV4::ExecutableCompilationUnit>
//      QQmlContextData::typeCompilationUnit() const
extern "C" Q_DECL_EXPORT
QQmlRefPointer<QV4::ExecutableCompilationUnit> *ritual_ZNK15QQmlContextData19typeCompilationUnitEv(
    const QQmlContextData *self) {
  return new QQmlRefPointer<QV4::ExecutableCompilationUnit>(
      self->typeCompilationUnit());
}

//  void QQmlContextData::setTypeCompilationUnit(const
//      QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData22setTypeCompilationUnitERK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEE(
    QQmlContextData *self,
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *unit) {
  self->setTypeCompilationUnit(*unit);
}

//  void QQmlContextData::initFromTypeCompilationUnit(const
//      QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, int
//      subComponentIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData27initFromTypeCompilationUnitERK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEEi(
    QQmlContextData *self,
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *unit,
    int subComponentIndex) {
  self->initFromTypeCompilationUnit(*unit, subComponentIndex);
}

//  QQmlRefPointer<QQmlContextData> QQmlContextData::get(QQmlContext
//      *context)
extern "C" Q_DECL_EXPORT
QQmlRefPointer<QQmlContextData> *ritual_ZN15QQmlContextData3getEP11QQmlContext(
    QQmlContext *context) {
  return new QQmlRefPointer<QQmlContextData>(QQmlContextData::get(context));
}

//  void QQmlContextData::emitDestruction()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData15emitDestructionEv(QQmlContextData *self) {
  self->emitDestruction();
}

//  void QQmlContextData::clearExpressions()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData16clearExpressionsEv(QQmlContextData *self) {
  self->clearExpressions();
}

//  void QQmlContextData::clearContextRecursively()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData23clearContextRecursivelyEv(
    QQmlContextData *self) {
  self->clearContextRecursively();
}

//  void QQmlContextData::clearChildrenAndSiblings()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData24clearChildrenAndSiblingsEv(
    QQmlContextData *self) {
  self->clearChildrenAndSiblings();
}

//  void QQmlContextData::clearImportedScripts()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData20clearImportedScriptsEv(
    QQmlContextData *self) {
  self->clearImportedScripts();
}

//  void QQmlContextData::clearOwnedObjects()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData17clearOwnedObjectsEv(QQmlContextData *self) {
  self->clearOwnedObjects();
}

//  void QQmlContextData::clearContextGuards()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData18clearContextGuardsEv(
    QQmlContextData *self) {
  self->clearContextGuards();
}

//  void QQmlContextData::clearIdValues()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData13clearIdValuesEv(QQmlContextData *self) {
  self->clearIdValues();
}

//  void QQmlContextData::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData10invalidateEv(QQmlContextData *self) {
  self->invalidate();
}

//  bool QQmlContextData::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QQmlContextData7isValidEv(const QQmlContextData *self) {
  return self->isValid();
}

//  bool QQmlContextData::isInternal() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QQmlContextData10isInternalEv(const QQmlContextData *self) {
  return self->isInternal();
}

//  void QQmlContextData::setInternal(bool isInternal)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData11setInternalEb(
    QQmlContextData *self,
    bool isInternal) {
  self->setInternal(isInternal);
}

//  bool QQmlContextData::isJSContext() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QQmlContextData11isJSContextEv(
    const QQmlContextData *self) {
  return self->isJSContext();
}

//  void QQmlContextData::setJSContext(bool isJSContext)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData12setJSContextEb(
    QQmlContextData *self,
    bool isJSContext) {
  self->setJSContext(isJSContext);
}

//  bool QQmlContextData::isPragmaLibraryContext() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QQmlContextData22isPragmaLibraryContextEv(
    const QQmlContextData *self) {
  return self->isPragmaLibraryContext();
}

//  void QQmlContextData::setPragmaLibraryContext(bool library)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData23setPragmaLibraryContextEb(
    QQmlContextData *self,
    bool library) {
  self->setPragmaLibraryContext(library);
}

//  QQmlRefPointer<QQmlContextData> QQmlContextData::parent() const
extern "C" Q_DECL_EXPORT
QQmlRefPointer<QQmlContextData> *ritual_ZNK15QQmlContextData6parentEv(
    const QQmlContextData *self) {
  return new QQmlRefPointer<QQmlContextData>(self->parent());
}

//  void QQmlContextData::clearParent()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData11clearParentEv(QQmlContextData *self) {
  self->clearParent();
}

//  void QQmlContextData::refreshExpressions()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData18refreshExpressionsEv(
    QQmlContextData *self) {
  self->refreshExpressions();
}

//  void QQmlContextData::addOwnedObject(QQmlData *ownedObject)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData14addOwnedObjectEP8QQmlData(
    QQmlContextData *self,
    QQmlData *ownedObject) {
  self->addOwnedObject(ownedObject);
}

//  QQmlData *QQmlContextData::ownedObjects() const
extern "C" Q_DECL_EXPORT
QQmlData *ritual_ZNK15QQmlContextData12ownedObjectsEv(
    const QQmlContextData *self) {
  return self->ownedObjects();
}

//  void QQmlContextData::setOwnedObjects(QQmlData *ownedObjects)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData15setOwnedObjectsEP8QQmlData(
    QQmlContextData *self,
    QQmlData *ownedObjects) {
  self->setOwnedObjects(ownedObjects);
}

//  void QQmlContextData::installContext(QQmlData *ddata, QmlObjectKind kind)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData14installContextEP8QQmlDataNS_13QmlObjectKindE(
    QQmlContextData *self,
    QQmlData *ddata,
    QQmlContextData::QmlObjectKind kind) {
  self->installContext(ddata, kind);
}

//  QUrl QQmlContextData::resolvedUrl(const QUrl &a0) const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK15QQmlContextData11resolvedUrlERK4QUrl(
    const QQmlContextData *self,
    const QUrl *a0) {
  return new QUrl(self->resolvedUrl(*a0));
}

//  QQmlContext *QQmlContextData::asQQmlContext()
extern "C" Q_DECL_EXPORT
QQmlContext *ritual_ZN15QQmlContextData13asQQmlContextEv(
    QQmlContextData *self) {
  return self->asQQmlContext();
}

//  QQmlContextPrivate *QQmlContextData::asQQmlContextPrivate()
extern "C" Q_DECL_EXPORT
QQmlContextPrivate *ritual_ZN15QQmlContextData20asQQmlContextPrivateEv(
    QQmlContextData *self) {
  return self->asQQmlContextPrivate();
}

//  QObject *QQmlContextData::contextObject() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK15QQmlContextData13contextObjectEv(
    const QQmlContextData *self) {
  return self->contextObject();
}

//  void QQmlContextData::setContextObject(QObject *contextObject)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData16setContextObjectEP7QObject(
    QQmlContextData *self,
    QObject *contextObject) {
  self->setContextObject(contextObject);
}

//  void QQmlContextData::deepClearContextObject(QObject *contextObject)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData22deepClearContextObjectEP7QObject(
    QQmlContextData *self,
    QObject *contextObject) {
  self->deepClearContextObject(contextObject);
}

//  QQmlEngine *QQmlContextData::engine() const
extern "C" Q_DECL_EXPORT
QQmlEngine *ritual_ZNK15QQmlContextData6engineEv(
    const QQmlContextData *self) {
  return self->engine();
}

//  void QQmlContextData::setEngine(QQmlEngine *engine)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData9setEngineEP10QQmlEngine(
    QQmlContextData *self,
    QQmlEngine *engine) {
  self->setEngine(engine);
}

//  QQmlContext *QQmlContextData::publicContext() const
extern "C" Q_DECL_EXPORT
QQmlContext *ritual_ZNK15QQmlContextData13publicContextEv(
    const QQmlContextData *self) {
  return self->publicContext();
}

//  void QQmlContextData::clearPublicContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData18clearPublicContextEv(
    QQmlContextData *self) {
  self->clearPublicContext();
}

//  void QQmlContextData::setExpressions(QQmlJavaScriptExpression
//      *expressions)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData14setExpressionsEP24QQmlJavaScriptExpression(
    QQmlContextData *self,
    QQmlJavaScriptExpression *expressions) {
  self->setExpressions(expressions);
}

//  QQmlJavaScriptExpression *QQmlContextData::expressions() const
extern "C" Q_DECL_EXPORT
QQmlJavaScriptExpression *ritual_ZNK15QQmlContextData11expressionsEv(
    const QQmlContextData *self) {
  return self->expressions();
}

//  QQmlJavaScriptExpression *QQmlContextData::takeExpressions()
extern "C" Q_DECL_EXPORT
QQmlJavaScriptExpression *ritual_ZN15QQmlContextData15takeExpressionsEv(
    QQmlContextData *self) {
  return self->takeExpressions();
}

//  void QQmlContextData::setChildContexts(const
//      QQmlRefPointer<QQmlContextData> &childContexts)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData16setChildContextsERK14QQmlRefPointerIS_E(
    QQmlContextData *self,
    const QQmlRefPointer<QQmlContextData> *childContexts) {
  self->setChildContexts(*childContexts);
}

//  QQmlRefPointer<QQmlContextData> QQmlContextData::childContexts() const
extern "C" Q_DECL_EXPORT
QQmlRefPointer<QQmlContextData> *ritual_ZNK15QQmlContextData13childContextsEv(
    const QQmlContextData *self) {
  return new QQmlRefPointer<QQmlContextData>(self->childContexts());
}

//  QQmlRefPointer<QQmlContextData> QQmlContextData::takeChildContexts()
extern "C" Q_DECL_EXPORT
QQmlRefPointer<QQmlContextData> *ritual_ZN15QQmlContextData17takeChildContextsEv(
    QQmlContextData *self) {
  return new QQmlRefPointer<QQmlContextData>(self->takeChildContexts());
}

//  QQmlRefPointer<QQmlContextData> QQmlContextData::nextChild() const
extern "C" Q_DECL_EXPORT
QQmlRefPointer<QQmlContextData> *ritual_ZNK15QQmlContextData9nextChildEv(
    const QQmlContextData *self) {
  return new QQmlRefPointer<QQmlContextData>(self->nextChild());
}

//  int QQmlContextData::numIdValues() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QQmlContextData11numIdValuesEv(const QQmlContextData *self) {
  return self->numIdValues();
}

//  void QQmlContextData::setIdValue(int index, QObject *idValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData10setIdValueEiP7QObject(
    QQmlContextData *self,
    int index,
    QObject *idValue) {
  self->setIdValue(index, idValue);
}

//  bool QQmlContextData::isIdValueSet(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QQmlContextData12isIdValueSetEi(
    const QQmlContextData *self,
    int index) {
  return self->isIdValueSet(index);
}

//  QQmlNotifier *QQmlContextData::idValueBindings(int index) const
extern "C" Q_DECL_EXPORT
QQmlNotifier *ritual_ZNK15QQmlContextData15idValueBindingsEi(
    const QQmlContextData *self,
    int index) {
  return self->idValueBindings(index);
}

//  QObject *QQmlContextData::idValue(int index) const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK15QQmlContextData7idValueEi(
    const QQmlContextData *self,
    int index) {
  return self->idValue(index);
}

//  QString QQmlContextData::findObjectId(const QObject *obj) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QQmlContextData12findObjectIdEPK7QObject(
    const QQmlContextData *self,
    const QObject *obj) {
  return new QString(self->findObjectId(obj));
}

//  QUrl QQmlContextData::url() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK15QQmlContextData3urlEv(const QQmlContextData *self) {
  return new QUrl(self->url());
}

//  QString QQmlContextData::urlString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QQmlContextData9urlStringEv(
    const QQmlContextData *self) {
  return new QString(self->urlString());
}

//  void QQmlContextData::setBaseUrlString(const QString &baseUrlString)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData16setBaseUrlStringERK7QString(
    QQmlContextData *self,
    const QString *baseUrlString) {
  self->setBaseUrlString(*baseUrlString);
}

//  QString QQmlContextData::baseUrlString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QQmlContextData13baseUrlStringEv(
    const QQmlContextData *self) {
  return new QString(self->baseUrlString());
}

//  void QQmlContextData::setBaseUrl(const QUrl &baseUrl)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData10setBaseUrlERK4QUrl(
    QQmlContextData *self,
    const QUrl *baseUrl) {
  self->setBaseUrl(*baseUrl);
}

//  QUrl QQmlContextData::baseUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK15QQmlContextData7baseUrlEv(const QQmlContextData *self) {
  return new QUrl(self->baseUrl());
}

//  QQmlRefPointer<QQmlTypeNameCache> QQmlContextData::imports() const
extern "C" Q_DECL_EXPORT
QQmlRefPointer<QQmlTypeNameCache> *ritual_ZNK15QQmlContextData7importsEv(
    const QQmlContextData *self) {
  return new QQmlRefPointer<QQmlTypeNameCache>(self->imports());
}

//  void QQmlContextData::setImports(const QQmlRefPointer<QQmlTypeNameCache>
//      &imports)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData10setImportsERK14QQmlRefPointerI17QQmlTypeNameCacheE(
    QQmlContextData *self,
    const QQmlRefPointer<QQmlTypeNameCache> *imports) {
  self->setImports(*imports);
}

//  QQmlIncubatorPrivate *QQmlContextData::incubator() const
extern "C" Q_DECL_EXPORT
QQmlIncubatorPrivate *ritual_ZNK15QQmlContextData9incubatorEv(
    const QQmlContextData *self) {
  return self->incubator();
}

//  void QQmlContextData::setIncubator(QQmlIncubatorPrivate *incubator)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData12setIncubatorEP20QQmlIncubatorPrivate(
    QQmlContextData *self,
    QQmlIncubatorPrivate *incubator) {
  self->setIncubator(incubator);
}

//  QObject *QQmlContextData::extraObject() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK15QQmlContextData11extraObjectEv(
    const QQmlContextData *self) {
  return self->extraObject();
}

//  void QQmlContextData::setExtraObject(QObject *extraObject)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData14setExtraObjectEP7QObject(
    QQmlContextData *self,
    QObject *extraObject) {
  self->setExtraObject(extraObject);
}

//  bool QQmlContextData::isRootObjectInCreation() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QQmlContextData22isRootObjectInCreationEv(
    const QQmlContextData *self) {
  return self->isRootObjectInCreation();
}

//  void QQmlContextData::setRootObjectInCreation(bool rootInCreation)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData23setRootObjectInCreationEb(
    QQmlContextData *self,
    bool rootInCreation) {
  self->setRootObjectInCreation(rootInCreation);
}

//  QV4::ReturnedValue QQmlContextData::importedScripts() const
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZNK15QQmlContextData15importedScriptsEv(
    const QQmlContextData *self) {
  return self->importedScripts();
}

//  void QQmlContextData::setImportedScripts(QV4::ExecutionEngine *engine,
//      QV4::Value scripts)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData18setImportedScriptsEPN3QV415ExecutionEngineENS0_5ValueE(
    QQmlContextData *self,
    QV4::ExecutionEngine *engine,
    const QV4::Value *scripts) {
  self->setImportedScripts(engine, *scripts);
}

//  void QQmlContextData::setImportedScripts(QV4::ExecutionEngine *engine,
//      QV4::ReturnedValue scripts)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData18setImportedScriptsEPN3QV415ExecutionEngineEy(
    QQmlContextData *self,
    QV4::ExecutionEngine *engine,
    QV4::ReturnedValue scripts) {
  self->setImportedScripts(engine, scripts);
}

//  QQmlRefPointer<QQmlContextData> QQmlContextData::linkedContext() const
extern "C" Q_DECL_EXPORT
QQmlRefPointer<QQmlContextData> *ritual_ZNK15QQmlContextData13linkedContextEv(
    const QQmlContextData *self) {
  return new QQmlRefPointer<QQmlContextData>(self->linkedContext());
}

//  void QQmlContextData::setLinkedContext(const
//      QQmlRefPointer<QQmlContextData> &context)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData16setLinkedContextERK14QQmlRefPointerIS_E(
    QQmlContextData *self,
    const QQmlRefPointer<QQmlContextData> *context) {
  self->setLinkedContext(*context);
}

//  bool QQmlContextData::hasUnresolvedNames() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QQmlContextData18hasUnresolvedNamesEv(
    const QQmlContextData *self) {
  return self->hasUnresolvedNames();
}

//  void QQmlContextData::setUnresolvedNames(bool hasUnresolvedNames)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData18setUnresolvedNamesEb(
    QQmlContextData *self,
    bool hasUnresolvedNames) {
  self->setUnresolvedNames(hasUnresolvedNames);
}

//  QQmlComponentAttached *QQmlContextData::componentAttacheds() const
extern "C" Q_DECL_EXPORT
QQmlComponentAttached *ritual_ZNK15QQmlContextData18componentAttachedsEv(
    const QQmlContextData *self) {
  return self->componentAttacheds();
}

//  void QQmlContextData::addComponentAttached(QQmlComponentAttached
//      *attached)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData20addComponentAttachedEP21QQmlComponentAttached(
    QQmlContextData *self,
    QQmlComponentAttached *attached) {
  self->addComponentAttached(attached);
}

//  void QQmlContextData::addExpression(QQmlJavaScriptExpression *expression)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData13addExpressionEP24QQmlJavaScriptExpression(
    QQmlContextData *self,
    QQmlJavaScriptExpression *expression) {
  self->addExpression(expression);
}

//  bool QQmlContextData::valueTypesAreAddressable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QQmlContextData24valueTypesAreAddressableEv(
    const QQmlContextData *self) {
  return self->valueTypesAreAddressable();
}

//  bool QQmlContextData::valueTypesAreAssertable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QQmlContextData23valueTypesAreAssertableEv(
    const QQmlContextData *self) {
  return self->valueTypesAreAssertable();
}

//  QQmlContextData::QQmlContextData(Ownership ownership, QQmlContext
//      *publicContext, const QQmlRefPointer<QQmlContextData> &parent,
//      QQmlEngine *engine)
extern "C" Q_DECL_EXPORT
QQmlContextData *ritual_ZN15QQmlContextDataC1ENS_9OwnershipEP11QQmlContextRK14QQmlRefPointerIS_EP10QQmlEngine(
    QQmlContextData::Ownership ownership,
    QQmlContext *publicContext,
    const QQmlRefPointer<QQmlContextData> *parent,
    QQmlEngine *engine) {
  return new QQmlContextData(ownership, publicContext, *parent, engine);
}

//  QQmlContextData::~QQmlContextData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextDataD1Ev(QQmlContextData *self) {
  delete self;
}

//  bool QQmlContextData::hasExpressionsToRun(bool isGlobalRefresh) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QQmlContextData19hasExpressionsToRunEb(
    const QQmlContextData *self,
    bool isGlobalRefresh) {
  return self->hasExpressionsToRun(isGlobalRefresh);
}

//  void QQmlContextData::refreshExpressionsRecursive(bool isGlobal)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData27refreshExpressionsRecursiveEb(
    QQmlContextData *self,
    bool isGlobal) {
  self->refreshExpressionsRecursive(isGlobal);
}

//  void
//      QQmlContextData::refreshExpressionsRecursive(QQmlJavaScriptExpression
//      *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData27refreshExpressionsRecursiveEP24QQmlJavaScriptExpression(
    QQmlContextData *self,
    QQmlJavaScriptExpression *a0) {
  self->refreshExpressionsRecursive(a0);
}

//  void QQmlContextData::initPropertyNames() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QQmlContextData17initPropertyNamesEv(
    const QQmlContextData *self) {
  self->initPropertyNames();
}

//  void QQmlContextData::ensurePropertyNames() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QQmlContextData19ensurePropertyNamesEv(
    const QQmlContextData *self) {
  self->ensurePropertyNames();
}

//  a QQmlRefPointer<QQmlContextData> a ritual of QQmlContextData gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlContextData__QQmlRefPointer_QQmlContextData(
    QQmlRefPointer<QQmlContextData> *self) {
  delete self;
}

//  a QQmlRefPointer<QV4::ExecutableCompilationUnit> a ritual of
//      QQmlContextData gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlContextData__QQmlRefPointer_QV4_ExecutableCompilationUnit(
    QQmlRefPointer<QV4::ExecutableCompilationUnit> *self) {
  delete self;
}

//  a QQmlRefPointer<QQmlTypeNameCache> a ritual of QQmlContextData gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlContextData__QQmlRefPointer_QQmlTypeNameCache(
    QQmlRefPointer<QQmlTypeNameCache> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQmlContextData * QQmlContextData::m_parent
extern "C" Q_DECL_EXPORT
QQmlContextData *ritual_get_15QQmlContextData8m_parent(
    QQmlContextData *self) {
  return self->m_parent;
}

//  writes the data member QQmlContextData * QQmlContextData::m_parent
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData8m_parent(
    QQmlContextData *self,
    QQmlContextData *value) {
  self->m_parent = value;
}

//  reads the data member QQmlEngine * QQmlContextData::m_engine
extern "C" Q_DECL_EXPORT
QQmlEngine *ritual_get_15QQmlContextData8m_engine(QQmlContextData *self) {
  return self->m_engine;
}

//  writes the data member QQmlEngine * QQmlContextData::m_engine
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData8m_engine(
    QQmlContextData *self,
    QQmlEngine *value) {
  self->m_engine = value;
}

//  reads the data member quint32 QQmlContextData::m_refCount
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QQmlContextData10m_refCount(QQmlContextData *self) {
  return self->m_refCount;
}

//  writes the data member quint32 QQmlContextData::m_refCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData10m_refCount(
    QQmlContextData *self,
    quint32 value) {
  self->m_refCount = value;
}

//  reads the data member quint32 QQmlContextData::m_isInternal
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QQmlContextData12m_isInternal(QQmlContextData *self) {
  return self->m_isInternal;
}

//  writes the data member quint32 QQmlContextData::m_isInternal
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData12m_isInternal(
    QQmlContextData *self,
    quint32 value) {
  self->m_isInternal = value;
}

//  reads the data member quint32 QQmlContextData::m_isJSContext
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QQmlContextData13m_isJSContext(QQmlContextData *self) {
  return self->m_isJSContext;
}

//  writes the data member quint32 QQmlContextData::m_isJSContext
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData13m_isJSContext(
    QQmlContextData *self,
    quint32 value) {
  self->m_isJSContext = value;
}

//  reads the data member quint32 QQmlContextData::m_isPragmaLibraryContext
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QQmlContextData24m_isPragmaLibraryContext(
    QQmlContextData *self) {
  return self->m_isPragmaLibraryContext;
}

//  writes the data member quint32 QQmlContextData::m_isPragmaLibraryContext
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData24m_isPragmaLibraryContext(
    QQmlContextData *self,
    quint32 value) {
  self->m_isPragmaLibraryContext = value;
}

//  reads the data member quint32 QQmlContextData::m_unresolvedNames
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QQmlContextData17m_unresolvedNames(
    QQmlContextData *self) {
  return self->m_unresolvedNames;
}

//  writes the data member quint32 QQmlContextData::m_unresolvedNames
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData17m_unresolvedNames(
    QQmlContextData *self,
    quint32 value) {
  self->m_unresolvedNames = value;
}

//  reads the data member quint32 QQmlContextData::m_hasEmittedDestruction
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QQmlContextData23m_hasEmittedDestruction(
    QQmlContextData *self) {
  return self->m_hasEmittedDestruction;
}

//  writes the data member quint32 QQmlContextData::m_hasEmittedDestruction
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData23m_hasEmittedDestruction(
    QQmlContextData *self,
    quint32 value) {
  self->m_hasEmittedDestruction = value;
}

//  reads the data member quint32 QQmlContextData::m_isRootObjectInCreation
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QQmlContextData24m_isRootObjectInCreation(
    QQmlContextData *self) {
  return self->m_isRootObjectInCreation;
}

//  writes the data member quint32 QQmlContextData::m_isRootObjectInCreation
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData24m_isRootObjectInCreation(
    QQmlContextData *self,
    quint32 value) {
  self->m_isRootObjectInCreation = value;
}

//  reads the data member quint32 QQmlContextData::m_ownedByParent
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QQmlContextData15m_ownedByParent(
    QQmlContextData *self) {
  return self->m_ownedByParent;
}

//  writes the data member quint32 QQmlContextData::m_ownedByParent
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData15m_ownedByParent(
    QQmlContextData *self,
    quint32 value) {
  self->m_ownedByParent = value;
}

//  reads the data member quint32 QQmlContextData::m_ownedByPublicContext
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QQmlContextData22m_ownedByPublicContext(
    QQmlContextData *self) {
  return self->m_ownedByPublicContext;
}

//  writes the data member quint32 QQmlContextData::m_ownedByPublicContext
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData22m_ownedByPublicContext(
    QQmlContextData *self,
    quint32 value) {
  self->m_ownedByPublicContext = value;
}

//  reads the data member quint32 QQmlContextData::m_hasExtraObject
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QQmlContextData16m_hasExtraObject(
    QQmlContextData *self) {
  return self->m_hasExtraObject;
}

//  writes the data member quint32 QQmlContextData::m_hasExtraObject
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData16m_hasExtraObject(
    QQmlContextData *self,
    quint32 value) {
  self->m_hasExtraObject = value;
}

//  reads the data member quint32 QQmlContextData::m_hasWeakImportedScripts
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QQmlContextData24m_hasWeakImportedScripts(
    QQmlContextData *self) {
  return self->m_hasWeakImportedScripts;
}

//  writes the data member quint32 QQmlContextData::m_hasWeakImportedScripts
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData24m_hasWeakImportedScripts(
    QQmlContextData *self,
    quint32 value) {
  self->m_hasWeakImportedScripts = value;
}

//  reads the data member quint32 QQmlContextData::m_dummy
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QQmlContextData7m_dummy(QQmlContextData *self) {
  return self->m_dummy;
}

//  writes the data member quint32 QQmlContextData::m_dummy
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData7m_dummy(
    QQmlContextData *self,
    quint32 value) {
  self->m_dummy = value;
}

//  reads the data member QQmlContext * QQmlContextData::m_publicContext
extern "C" Q_DECL_EXPORT
QQmlContext *ritual_get_15QQmlContextData15m_publicContext(
    QQmlContextData *self) {
  return self->m_publicContext;
}

//  writes the data member QQmlContext * QQmlContextData::m_publicContext
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData15m_publicContext(
    QQmlContextData *self,
    QQmlContext *value) {
  self->m_publicContext = value;
}

//  reads the data member int QQmlContextData::m_componentObjectIndex
extern "C" Q_DECL_EXPORT
int ritual_get_15QQmlContextData22m_componentObjectIndex(
    QQmlContextData *self) {
  return self->m_componentObjectIndex;
}

//  writes the data member int QQmlContextData::m_componentObjectIndex
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData22m_componentObjectIndex(
    QQmlContextData *self,
    int value) {
  self->m_componentObjectIndex = value;
}

//  reads the data member QV4::IdentifierHash
//      QQmlContextData::m_propertyNameCache
extern "C" Q_DECL_EXPORT
QV4::IdentifierHash *ritual_get_15QQmlContextData19m_propertyNameCache(
    QQmlContextData *self) {
  return &self->m_propertyNameCache;
}

//  reads the data member QObject * QQmlContextData::m_contextObject
extern "C" Q_DECL_EXPORT
QObject *ritual_get_15QQmlContextData15m_contextObject(
    QQmlContextData *self) {
  return self->m_contextObject;
}

//  writes the data member QObject * QQmlContextData::m_contextObject
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData15m_contextObject(
    QQmlContextData *self,
    QObject *value) {
  self->m_contextObject = value;
}

//  reads the data member QUrl QQmlContextData::m_baseUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_15QQmlContextData9m_baseUrl(QQmlContextData *self) {
  return &self->m_baseUrl;
}

//  writes the data member QUrl QQmlContextData::m_baseUrl
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData9m_baseUrl(
    QQmlContextData *self,
    const QUrl *value) {
  self->m_baseUrl = *value;
}

//  reads the data member QString QQmlContextData::m_baseUrlString
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QQmlContextData15m_baseUrlString(
    QQmlContextData *self) {
  return new QString(self->m_baseUrlString);
}

//  writes the data member QString QQmlContextData::m_baseUrlString
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData15m_baseUrlString(
    QQmlContextData *self,
    const QString *value) {
  self->m_baseUrlString = *value;
}

//  reads the data member QQmlContextData * QQmlContextData::m_childContexts
extern "C" Q_DECL_EXPORT
QQmlContextData *ritual_get_15QQmlContextData15m_childContexts(
    QQmlContextData *self) {
  return self->m_childContexts;
}

//  writes the data member QQmlContextData * QQmlContextData::m_childContexts
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData15m_childContexts(
    QQmlContextData *self,
    QQmlContextData *value) {
  self->m_childContexts = value;
}

//  reads the data member QQmlContextData * QQmlContextData::m_nextChild
extern "C" Q_DECL_EXPORT
QQmlContextData *ritual_get_15QQmlContextData11m_nextChild(
    QQmlContextData *self) {
  return self->m_nextChild;
}

//  writes the data member QQmlContextData * QQmlContextData::m_nextChild
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData11m_nextChild(
    QQmlContextData *self,
    QQmlContextData *value) {
  self->m_nextChild = value;
}

//  reads the data member QQmlContextData ** QQmlContextData::m_prevChild
extern "C" Q_DECL_EXPORT
QQmlContextData **ritual_get_15QQmlContextData11m_prevChild(
    QQmlContextData *self) {
  return self->m_prevChild;
}

//  writes the data member QQmlContextData ** QQmlContextData::m_prevChild
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData11m_prevChild(
    QQmlContextData *self,
    QQmlContextData **value) {
  self->m_prevChild = value;
}

//  reads the data member QQmlJavaScriptExpression *
//      QQmlContextData::m_expressions
extern "C" Q_DECL_EXPORT
QQmlJavaScriptExpression *ritual_get_15QQmlContextData13m_expressions(
    QQmlContextData *self) {
  return self->m_expressions;
}

//  writes the data member QQmlJavaScriptExpression *
//      QQmlContextData::m_expressions
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData13m_expressions(
    QQmlContextData *self,
    QQmlJavaScriptExpression *value) {
  self->m_expressions = value;
}

//  reads the data member QQmlData * QQmlContextData::m_ownedObjects
extern "C" Q_DECL_EXPORT
QQmlData *ritual_get_15QQmlContextData14m_ownedObjects(
    QQmlContextData *self) {
  return self->m_ownedObjects;
}

//  writes the data member QQmlData * QQmlContextData::m_ownedObjects
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData14m_ownedObjects(
    QQmlContextData *self,
    QQmlData *value) {
  self->m_ownedObjects = value;
}

//  reads the data member QQmlGuardedContextData *
//      QQmlContextData::m_contextGuards
extern "C" Q_DECL_EXPORT
QQmlGuardedContextData *ritual_get_15QQmlContextData15m_contextGuards(
    QQmlContextData *self) {
  return self->m_contextGuards;
}

//  writes the data member QQmlGuardedContextData *
//      QQmlContextData::m_contextGuards
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData15m_contextGuards(
    QQmlContextData *self,
    QQmlGuardedContextData *value) {
  self->m_contextGuards = value;
}

//  reads the data member ContextGuard * QQmlContextData::m_idValues
extern "C" Q_DECL_EXPORT
QQmlContextData::ContextGuard *ritual_get_15QQmlContextData10m_idValues(
    QQmlContextData *self) {
  return self->m_idValues;
}

//  writes the data member ContextGuard * QQmlContextData::m_idValues
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData10m_idValues(
    QQmlContextData *self,
    QQmlContextData::ContextGuard *value) {
  self->m_idValues = value;
}

//  reads the data member int QQmlContextData::m_idValueCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QQmlContextData14m_idValueCount(QQmlContextData *self) {
  return self->m_idValueCount;
}

//  writes the data member int QQmlContextData::m_idValueCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData14m_idValueCount(
    QQmlContextData *self,
    int value) {
  self->m_idValueCount = value;
}

//  reads the data member QQmlComponentAttached *
//      QQmlContextData::m_componentAttacheds
extern "C" Q_DECL_EXPORT
QQmlComponentAttached *ritual_get_15QQmlContextData20m_componentAttacheds(
    QQmlContextData *self) {
  return self->m_componentAttacheds;
}

//  writes the data member QQmlComponentAttached *
//      QQmlContextData::m_componentAttacheds
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlContextData20m_componentAttacheds(
    QQmlContextData *self,
    QQmlComponentAttached *value) {
  self->m_componentAttacheds = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  int QQmlContextData::propertyIndex(const QString &name) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QQmlContextData13propertyIndexERK7QString(
    const QQmlContextData *self,
    const QString *name) {
  return self->propertyIndex(*name);
}

//  int QQmlContextData::propertyIndex(QV4::Heap::String *name) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QQmlContextData13propertyIndexEPN3QV44Heap6StringE(
    const QQmlContextData *self,
    QV4::Heap::String *name) {
  return self->propertyIndex(name);
}

//  void QQmlContextData::addPropertyNameAndIndex(const QString &name, int
//      index)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlContextData23addPropertyNameAndIndexERK7QStringi(
    QQmlContextData *self,
    const QString *name,
    int index) {
  self->addPropertyNameAndIndex(*name, index);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlContextData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlContextData() {
  return new QMetaType(QMetaType::fromType<QQmlContextData>());
}
