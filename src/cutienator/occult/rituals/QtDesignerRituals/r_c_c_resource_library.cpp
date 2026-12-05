//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/rcc_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the destructor and
//  'parseCompressionLevel' are left out, with the code taken for them,
//  and so is the line pulling in 'zstd.h': where Qt is built with zstd
//  they call 'ZSTD_freeCCtx' and 'ZSTD_maxCLevel' of zstd, a library
//  outside Qt. Kept as it is when the generator runs again.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/rcc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/rcc_p.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qdebug.h>
#include <QtCore/qdir.h>
#include <QtCore/qdiriterator.h>
#include <QtCore/qfile.h>
#include <QtCore/qiodevice.h>
#include <QtCore/qlocale.h>
#include <QtCore/qstack.h>
#include <QtCore/qxmlstream.h>
#include <algorithm>
#if QT_CONFIG(zstd)
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only WITH Qt-GPL-exception-1.0
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 769, as _ZN18RCCResourceLibrary5resetEv
inline void RCCResourceLibrary::reset()
{
     if (m_root) {
        delete m_root;
        m_root = nullptr;
    }
    m_errorDevice = nullptr;
    m_failedResources.clear();
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 1325, as _ZN18RCCResourceLibrary28writeMangleNamespaceFunctionERK10QByteArray
inline void RCCResourceLibrary::writeMangleNamespaceFunction(const QByteArray &name)
{
    if (m_useNameSpace) {
        writeString("QT_RCC_MANGLE_NAMESPACE(");
        writeByteArray(name);
        writeChar(')');
    } else {
        writeByteArray(name);
    }
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 1336, as _ZN18RCCResourceLibrary25writeAddNamespaceFunctionERK10QByteArray
inline void RCCResourceLibrary::writeAddNamespaceFunction(const QByteArray &name)
{
    if (m_useNameSpace) {
        writeString("QT_RCC_PREPEND_NAMESPACE(");
        writeByteArray(name);
        writeChar(')');
    } else {
        writeByteArray(name);
    }
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 986, as _ZN18RCCResourceLibrary12writeDecimalEi
inline void RCCResourceLibrary::writeDecimal(int value)
{
    Q_ASSERT(m_format != RCCResourceLibrary::Binary);
    char buf[std::numeric_limits<int>::digits10 + 2];
    int n = snprintf(buf, sizeof(buf), "%d", value);
    write(buf, n);
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 46, as _ZN18RCCResourceLibrary14writeByteArrayERK10QByteArray
inline void RCCResourceLibrary::writeByteArray(const QByteArray &other)
{
    if (m_format == Pass2) {
        m_outDevice->write(other);
    } else {
        m_out.append(other);
    }
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 39, as _ZN18RCCResourceLibrary5writeEPKci
inline void RCCResourceLibrary::write(const char *str, int len)
{
    int n = m_out.size();
    m_out.resize(n + len);
    memcpy(m_out.data() + n, str, len);
}
//  -----------------------------------------------------------------------

//  void RCCResourceLibrary::setFormat(Format f)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary9setFormatENS_6FormatE(
    RCCResourceLibrary *self,
    RCCResourceLibrary::Format f) {
  self->setFormat(f);
}

//  Format RCCResourceLibrary::format() const
extern "C" Q_DECL_EXPORT
RCCResourceLibrary::Format ritual_ZNK18RCCResourceLibrary6formatEv(
    const RCCResourceLibrary *self) {
  return self->format();
}

//  void RCCResourceLibrary::setInputFiles(const QStringList &files)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary13setInputFilesERK5QListI7QStringE(
    RCCResourceLibrary *self,
    const QList<QString> *files) {
  self->setInputFiles(*files);
}

//  QStringList RCCResourceLibrary::inputFiles() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18RCCResourceLibrary10inputFilesEv(
    const RCCResourceLibrary *self) {
  return new QList<QString>(self->inputFiles());
}

//  void RCCResourceLibrary::setVerbose(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary10setVerboseEb(
    RCCResourceLibrary *self,
    bool b) {
  self->setVerbose(b);
}

//  bool RCCResourceLibrary::verbose() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18RCCResourceLibrary7verboseEv(
    const RCCResourceLibrary *self) {
  return self->verbose();
}

//  void RCCResourceLibrary::setInitName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary11setInitNameERK7QString(
    RCCResourceLibrary *self,
    const QString *name) {
  self->setInitName(*name);
}

//  QString RCCResourceLibrary::initName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18RCCResourceLibrary8initNameEv(
    const RCCResourceLibrary *self) {
  return new QString(self->initName());
}

//  void RCCResourceLibrary::setOutputName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary13setOutputNameERK7QString(
    RCCResourceLibrary *self,
    const QString *name) {
  self->setOutputName(*name);
}

//  QString RCCResourceLibrary::outputName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18RCCResourceLibrary10outputNameEv(
    const RCCResourceLibrary *self) {
  return new QString(self->outputName());
}

//  void RCCResourceLibrary::setCompressionAlgorithm(CompressionAlgorithm
//      algo)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary23setCompressionAlgorithmENS_20CompressionAlgorithmE(
    RCCResourceLibrary *self,
    RCCResourceLibrary::CompressionAlgorithm algo) {
  self->setCompressionAlgorithm(algo);
}

//  CompressionAlgorithm RCCResourceLibrary::compressionAlgorithm() const
extern "C" Q_DECL_EXPORT
RCCResourceLibrary::CompressionAlgorithm ritual_ZNK18RCCResourceLibrary20compressionAlgorithmEv(
    const RCCResourceLibrary *self) {
  return self->compressionAlgorithm();
}

//  void RCCResourceLibrary::setCompressLevel(int c)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary16setCompressLevelEi(
    RCCResourceLibrary *self,
    int c) {
  self->setCompressLevel(c);
}

//  int RCCResourceLibrary::compressLevel() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18RCCResourceLibrary13compressLevelEv(
    const RCCResourceLibrary *self) {
  return self->compressLevel();
}

//  void RCCResourceLibrary::setCompressThreshold(int t)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary20setCompressThresholdEi(
    RCCResourceLibrary *self,
    int t) {
  self->setCompressThreshold(t);
}

//  int RCCResourceLibrary::compressThreshold() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18RCCResourceLibrary17compressThresholdEv(
    const RCCResourceLibrary *self) {
  return self->compressThreshold();
}

//  void RCCResourceLibrary::setResourceRoot(const QString &root)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary15setResourceRootERK7QString(
    RCCResourceLibrary *self,
    const QString *root) {
  self->setResourceRoot(*root);
}

//  QString RCCResourceLibrary::resourceRoot() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18RCCResourceLibrary12resourceRootEv(
    const RCCResourceLibrary *self) {
  return new QString(self->resourceRoot());
}

//  void RCCResourceLibrary::setUseNameSpace(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary15setUseNameSpaceEb(
    RCCResourceLibrary *self,
    bool v) {
  self->setUseNameSpace(v);
}

//  bool RCCResourceLibrary::useNameSpace() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18RCCResourceLibrary12useNameSpaceEv(
    const RCCResourceLibrary *self) {
  return self->useNameSpace();
}

//  QStringList RCCResourceLibrary::failedResources() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18RCCResourceLibrary15failedResourcesEv(
    const RCCResourceLibrary *self) {
  return new QList<QString>(self->failedResources());
}

//  int RCCResourceLibrary::formatVersion() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18RCCResourceLibrary13formatVersionEv(
    const RCCResourceLibrary *self) {
  return self->formatVersion();
}

//  void RCCResourceLibrary::setNoZstd(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary9setNoZstdEb(
    RCCResourceLibrary *self,
    bool v) {
  self->setNoZstd(v);
}

//  bool RCCResourceLibrary::noZstd() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18RCCResourceLibrary6noZstdEv(
    const RCCResourceLibrary *self) {
  return self->noZstd();
}

//  void RCCResourceLibrary::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary5resetEv(RCCResourceLibrary *self) {
  self->reset();
}

//  void RCCResourceLibrary::writeMangleNamespaceFunction(const QByteArray
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary28writeMangleNamespaceFunctionERK10QByteArray(
    RCCResourceLibrary *self,
    const QByteArray *name) {
  self->writeMangleNamespaceFunction(*name);
}

//  void RCCResourceLibrary::writeAddNamespaceFunction(const QByteArray
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary25writeAddNamespaceFunctionERK10QByteArray(
    RCCResourceLibrary *self,
    const QByteArray *name) {
  self->writeAddNamespaceFunction(*name);
}

//  void RCCResourceLibrary::writeDecimal(int value)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary12writeDecimalEi(
    RCCResourceLibrary *self,
    int value) {
  self->writeDecimal(value);
}

//  void RCCResourceLibrary::writeChar(char c)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary9writeCharEc(
    RCCResourceLibrary *self,
    char c) {
  self->writeChar(c);
}

//  void RCCResourceLibrary::writeByteArray(const QByteArray &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary14writeByteArrayERK10QByteArray(
    RCCResourceLibrary *self,
    const QByteArray *a0) {
  self->writeByteArray(*a0);
}

//  void RCCResourceLibrary::write(const char *a0, int len)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary5writeEPKci(
    RCCResourceLibrary *self,
    const char *a0,
    int len) {
  self->write(a0, len);
}

//  void RCCResourceLibrary::writeString(const char *s)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary11writeStringEPKc(
    RCCResourceLibrary *self,
    const char *s) {
  self->writeString(s);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qglobal.h>

#if QT_CONFIG(zstd)
//  reads the data member ZSTD_CCtx * RCCResourceLibrary::m_zstdCCtx
extern "C" Q_DECL_EXPORT
ZSTD_CCtx *ritual_get_18RCCResourceLibrary10m_zstdCCtx(
    RCCResourceLibrary *self) {
  return self->m_zstdCCtx;
}
#endif  // QT_CONFIG(zstd)

#if QT_CONFIG(zstd)
//  writes the data member ZSTD_CCtx * RCCResourceLibrary::m_zstdCCtx
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary10m_zstdCCtx(
    RCCResourceLibrary *self,
    ZSTD_CCtx *value) {
  self->m_zstdCCtx = value;
}
#endif  // QT_CONFIG(zstd)

//  reads the data member RCCFileInfo * RCCResourceLibrary::m_root
extern "C" Q_DECL_EXPORT
RCCFileInfo *ritual_get_18RCCResourceLibrary6m_root(
    RCCResourceLibrary *self) {
  return self->m_root;
}

//  writes the data member RCCFileInfo * RCCResourceLibrary::m_root
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary6m_root(
    RCCResourceLibrary *self,
    RCCFileInfo *value) {
  self->m_root = value;
}

//  reads the data member QStringList RCCResourceLibrary::m_fileNames
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_18RCCResourceLibrary11m_fileNames(
    RCCResourceLibrary *self) {
  return &self->m_fileNames;
}

//  writes the data member QStringList RCCResourceLibrary::m_fileNames
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary11m_fileNames(
    RCCResourceLibrary *self,
    const QList<QString> *value) {
  self->m_fileNames = *value;
}

//  reads the data member QString RCCResourceLibrary::m_resourceRoot
extern "C" Q_DECL_EXPORT
QString *ritual_get_18RCCResourceLibrary14m_resourceRoot(
    RCCResourceLibrary *self) {
  return new QString(self->m_resourceRoot);
}

//  writes the data member QString RCCResourceLibrary::m_resourceRoot
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary14m_resourceRoot(
    RCCResourceLibrary *self,
    const QString *value) {
  self->m_resourceRoot = *value;
}

//  reads the data member QString RCCResourceLibrary::m_initName
extern "C" Q_DECL_EXPORT
QString *ritual_get_18RCCResourceLibrary10m_initName(
    RCCResourceLibrary *self) {
  return new QString(self->m_initName);
}

//  writes the data member QString RCCResourceLibrary::m_initName
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary10m_initName(
    RCCResourceLibrary *self,
    const QString *value) {
  self->m_initName = *value;
}

//  reads the data member QString RCCResourceLibrary::m_outputName
extern "C" Q_DECL_EXPORT
QString *ritual_get_18RCCResourceLibrary12m_outputName(
    RCCResourceLibrary *self) {
  return new QString(self->m_outputName);
}

//  writes the data member QString RCCResourceLibrary::m_outputName
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary12m_outputName(
    RCCResourceLibrary *self,
    const QString *value) {
  self->m_outputName = *value;
}

//  reads the data member Format RCCResourceLibrary::m_format
extern "C" Q_DECL_EXPORT
RCCResourceLibrary::Format ritual_get_18RCCResourceLibrary8m_format(
    RCCResourceLibrary *self) {
  return self->m_format;
}

//  writes the data member Format RCCResourceLibrary::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary8m_format(
    RCCResourceLibrary *self,
    RCCResourceLibrary::Format value) {
  self->m_format = value;
}

//  reads the data member bool RCCResourceLibrary::m_verbose
extern "C" Q_DECL_EXPORT
bool ritual_get_18RCCResourceLibrary9m_verbose(RCCResourceLibrary *self) {
  return self->m_verbose;
}

//  writes the data member bool RCCResourceLibrary::m_verbose
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary9m_verbose(
    RCCResourceLibrary *self,
    bool value) {
  self->m_verbose = value;
}

//  reads the data member CompressionAlgorithm
//      RCCResourceLibrary::m_compressionAlgo
extern "C" Q_DECL_EXPORT
RCCResourceLibrary::CompressionAlgorithm ritual_get_18RCCResourceLibrary17m_compressionAlgo(
    RCCResourceLibrary *self) {
  return self->m_compressionAlgo;
}

//  writes the data member CompressionAlgorithm
//      RCCResourceLibrary::m_compressionAlgo
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary17m_compressionAlgo(
    RCCResourceLibrary *self,
    RCCResourceLibrary::CompressionAlgorithm value) {
  self->m_compressionAlgo = value;
}

//  reads the data member int RCCResourceLibrary::m_compressLevel
extern "C" Q_DECL_EXPORT
int ritual_get_18RCCResourceLibrary15m_compressLevel(
    RCCResourceLibrary *self) {
  return self->m_compressLevel;
}

//  writes the data member int RCCResourceLibrary::m_compressLevel
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary15m_compressLevel(
    RCCResourceLibrary *self,
    int value) {
  self->m_compressLevel = value;
}

//  reads the data member int RCCResourceLibrary::m_compressThreshold
extern "C" Q_DECL_EXPORT
int ritual_get_18RCCResourceLibrary19m_compressThreshold(
    RCCResourceLibrary *self) {
  return self->m_compressThreshold;
}

//  writes the data member int RCCResourceLibrary::m_compressThreshold
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary19m_compressThreshold(
    RCCResourceLibrary *self,
    int value) {
  self->m_compressThreshold = value;
}

//  reads the data member int RCCResourceLibrary::m_treeOffset
extern "C" Q_DECL_EXPORT
int ritual_get_18RCCResourceLibrary12m_treeOffset(RCCResourceLibrary *self) {
  return self->m_treeOffset;
}

//  writes the data member int RCCResourceLibrary::m_treeOffset
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary12m_treeOffset(
    RCCResourceLibrary *self,
    int value) {
  self->m_treeOffset = value;
}

//  reads the data member int RCCResourceLibrary::m_namesOffset
extern "C" Q_DECL_EXPORT
int ritual_get_18RCCResourceLibrary13m_namesOffset(
    RCCResourceLibrary *self) {
  return self->m_namesOffset;
}

//  writes the data member int RCCResourceLibrary::m_namesOffset
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary13m_namesOffset(
    RCCResourceLibrary *self,
    int value) {
  self->m_namesOffset = value;
}

//  reads the data member int RCCResourceLibrary::m_dataOffset
extern "C" Q_DECL_EXPORT
int ritual_get_18RCCResourceLibrary12m_dataOffset(RCCResourceLibrary *self) {
  return self->m_dataOffset;
}

//  writes the data member int RCCResourceLibrary::m_dataOffset
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary12m_dataOffset(
    RCCResourceLibrary *self,
    int value) {
  self->m_dataOffset = value;
}

//  reads the data member quint32 RCCResourceLibrary::m_overallFlags
extern "C" Q_DECL_EXPORT
quint32 ritual_get_18RCCResourceLibrary14m_overallFlags(
    RCCResourceLibrary *self) {
  return self->m_overallFlags;
}

//  writes the data member quint32 RCCResourceLibrary::m_overallFlags
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary14m_overallFlags(
    RCCResourceLibrary *self,
    quint32 value) {
  self->m_overallFlags = value;
}

//  reads the data member bool RCCResourceLibrary::m_useNameSpace
extern "C" Q_DECL_EXPORT
bool ritual_get_18RCCResourceLibrary14m_useNameSpace(
    RCCResourceLibrary *self) {
  return self->m_useNameSpace;
}

//  writes the data member bool RCCResourceLibrary::m_useNameSpace
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary14m_useNameSpace(
    RCCResourceLibrary *self,
    bool value) {
  self->m_useNameSpace = value;
}

//  reads the data member QStringList RCCResourceLibrary::m_failedResources
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_18RCCResourceLibrary17m_failedResources(
    RCCResourceLibrary *self) {
  return &self->m_failedResources;
}

//  writes the data member QStringList RCCResourceLibrary::m_failedResources
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary17m_failedResources(
    RCCResourceLibrary *self,
    const QList<QString> *value) {
  self->m_failedResources = *value;
}

//  reads the data member QIODevice * RCCResourceLibrary::m_errorDevice
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_18RCCResourceLibrary13m_errorDevice(
    RCCResourceLibrary *self) {
  return self->m_errorDevice;
}

//  writes the data member QIODevice * RCCResourceLibrary::m_errorDevice
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary13m_errorDevice(
    RCCResourceLibrary *self,
    QIODevice *value) {
  self->m_errorDevice = value;
}

//  reads the data member QIODevice * RCCResourceLibrary::m_outDevice
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_18RCCResourceLibrary11m_outDevice(
    RCCResourceLibrary *self) {
  return self->m_outDevice;
}

//  writes the data member QIODevice * RCCResourceLibrary::m_outDevice
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary11m_outDevice(
    RCCResourceLibrary *self,
    QIODevice *value) {
  self->m_outDevice = value;
}

//  reads the data member QByteArray RCCResourceLibrary::m_out
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18RCCResourceLibrary5m_out(RCCResourceLibrary *self) {
  return &self->m_out;
}

//  writes the data member QByteArray RCCResourceLibrary::m_out
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary5m_out(
    RCCResourceLibrary *self,
    const QByteArray *value) {
  self->m_out = *value;
}

//  reads the data member quint8 RCCResourceLibrary::m_formatVersion
extern "C" Q_DECL_EXPORT
quint8 ritual_get_18RCCResourceLibrary15m_formatVersion(
    RCCResourceLibrary *self) {
  return self->m_formatVersion;
}

//  writes the data member quint8 RCCResourceLibrary::m_formatVersion
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary15m_formatVersion(
    RCCResourceLibrary *self,
    quint8 value) {
  self->m_formatVersion = value;
}

//  reads the data member bool RCCResourceLibrary::m_noZstd
extern "C" Q_DECL_EXPORT
bool ritual_get_18RCCResourceLibrary8m_noZstd(RCCResourceLibrary *self) {
  return self->m_noZstd;
}

//  writes the data member bool RCCResourceLibrary::m_noZstd
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary8m_noZstd(
    RCCResourceLibrary *self,
    bool value) {
  self->m_noZstd = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <QtCore/qstringview.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#if QT_CONFIG(zstd)
#  include <zstd.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only WITH Qt-GPL-exception-1.0
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 31, as local:rcc.cpp:CONSTANT_COMPRESSLEVEL_DEFAULT
enum {
    CONSTANT_USENAMESPACE = 1,
    CONSTANT_COMPRESSLEVEL_DEFAULT = -1,
    CONSTANT_ZSTDCOMPRESSLEVEL_CHECK = 1,   // Zstd level to check if compressing is a good idea
    CONSTANT_ZSTDCOMPRESSLEVEL_STORE = 14,  // Zstd level to actually store the data
    CONSTANT_COMPRESSTHRESHOLD_DEFAULT = 70
};

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 55, as local:rcc.cpp:msgOpenReadFailed
static inline QString msgOpenReadFailed(const QString &fname, const QString &why)
{
    return QString::fromLatin1("Unable to open %1 for reading: %2\n").arg(fname, why);
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 67, as local:rcc.cpp:RCCFileInfo
class RCCFileInfo
{
public:
    enum Flags
    {
        // must match qresource.cpp
        NoFlags = 0x00,
        Compressed = 0x01,
        Directory = 0x02,
        CompressedZstd = 0x04
    };


    RCCFileInfo() = default;
    RCCFileInfo(const QString &name, const QFileInfo &fileInfo, QLocale::Language language,
                QLocale::Territory territory, uint flags,
                RCCResourceLibrary::CompressionAlgorithm compressAlgo, int compressLevel,
                int compressThreshold, bool noZstd, bool isEmpty);

    ~RCCFileInfo();
    RCCFileInfo(const RCCFileInfo &) = delete;
    RCCFileInfo &operator=(const RCCFileInfo &) = delete;
    RCCFileInfo(RCCFileInfo &&) = default;
    RCCFileInfo &operator=(RCCFileInfo &&other) = delete;

    QString resourceName() const;

public:
    qint64 writeDataBlob(RCCResourceLibrary &lib, qint64 offset, QString *errorMessage);
    qint64 writeDataName(RCCResourceLibrary &, qint64 offset);
    void writeDataInfo(RCCResourceLibrary &lib);

    int m_flags = NoFlags;
    QLocale::Language m_language = QLocale::C;
    QLocale::Territory m_territory = QLocale::AnyTerritory;
    QString m_name;
    QFileInfo m_fileInfo;
    RCCFileInfo *m_parent = nullptr;
    QMultiHash<QString, RCCFileInfo *> m_children;

    RCCResourceLibrary::CompressionAlgorithm m_compressAlgo = RCCResourceLibrary::CompressionAlgorithm::Best;
    int m_compressLevel = CONSTANT_COMPRESSLEVEL_DEFAULT;
    int m_compressThreshold = CONSTANT_COMPRESSTHRESHOLD_DEFAULT;
    bool m_noZstd = false;
    bool m_isEmpty = false;

    qint64 m_nameOffset = 0;
    qint64 m_dataOffset = 0;
    qint64 m_childOffset = 0;
};

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 118, as local:rcc.cpp:RCCFileInfo::RCCFileInfo
inline RCCFileInfo::RCCFileInfo(const QString &name, const QFileInfo &fileInfo, QLocale::Language language,
                         QLocale::Territory territory, uint flags,
                         RCCResourceLibrary::CompressionAlgorithm compressAlgo, int compressLevel,
                         int compressThreshold, bool noZstd, bool isEmpty)
    : m_flags(flags),
      m_language(language),
      m_territory(territory),
      m_name(name),
      m_fileInfo(fileInfo),
      m_compressAlgo(compressAlgo),
      m_compressLevel(compressLevel),
      m_compressThreshold(compressThreshold),
      m_noZstd(noZstd),
      m_isEmpty(isEmpty)
{
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 135, as local:rcc.cpp:RCCFileInfo::~RCCFileInfo
inline RCCFileInfo::~RCCFileInfo()
{
    qDeleteAll(m_children);
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 140, as local:rcc.cpp:RCCFileInfo::resourceName
inline QString RCCFileInfo::resourceName() const
{
    QString resource = m_name;
    for (RCCFileInfo *p = m_parent; p; p = p->m_parent)
        resource = resource.prepend(p->m_name + u'/');
    resource.prepend(u':');
    return resource;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 149, as local:rcc.cpp:RCCFileInfo::writeDataInfo
inline void RCCFileInfo::writeDataInfo(RCCResourceLibrary &lib)
{
    const bool text = lib.m_format == RCCResourceLibrary::C_Code;
    const bool pass1 = lib.m_format == RCCResourceLibrary::Pass1;
    const bool python = lib.m_format == RCCResourceLibrary::Python_Code;
    //some info
    if (text || pass1) {
        if (m_language != QLocale::C) {
            lib.writeString("  // ");
            lib.writeByteArray(resourceName().toLocal8Bit());
            lib.writeString(" [");
            lib.writeByteArray(QByteArray::number(m_territory));
            lib.writeString("::");
            lib.writeByteArray(QByteArray::number(m_language));
            lib.writeString("[\n  ");
        } else {
            lib.writeString("  // ");
            lib.writeByteArray(resourceName().toLocal8Bit());
            lib.writeString("\n  ");
        }
    }

    //pointer data
    if (m_flags & RCCFileInfo::Directory) {
        // name offset
        lib.writeNumber4(m_nameOffset);

        // flags
        lib.writeNumber2(m_flags);

        // child count
        lib.writeNumber4(m_children.size());

        // first child offset
        lib.writeNumber4(m_childOffset);
    } else {
        // name offset
        lib.writeNumber4(m_nameOffset);

        // flags
        lib.writeNumber2(m_flags);

        // locale
        lib.writeNumber2(m_territory);
        lib.writeNumber2(m_language);

        //data offset
        lib.writeNumber4(m_dataOffset);
    }
    if (text || pass1)
        lib.writeChar('\n');
    else if (python)
        lib.writeString("\\\n");

    if (lib.formatVersion() >= 2) {
        // last modified time stamp
        const QDateTime lastModified = m_fileInfo.lastModified(QTimeZone::UTC);
        quint64 lastmod = quint64(lastModified.isValid() ? lastModified.toMSecsSinceEpoch() : 0);
        static const quint64 sourceDate = 1000 * qgetenv("QT_RCC_SOURCE_DATE_OVERRIDE").toULongLong();
        if (sourceDate != 0)
            lastmod = sourceDate;
        static const quint64 sourceDate2 = 1000 * qgetenv("SOURCE_DATE_EPOCH").toULongLong();
        if (sourceDate2 != 0)
            lastmod = sourceDate2;
        lib.writeNumber8(lastmod);
        if (text || pass1)
            lib.writeChar('\n');
        else if (python)
            lib.writeString("\\\n");
    }
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 221, as local:rcc.cpp:RCCFileInfo::writeDataBlob
inline qint64 RCCFileInfo::writeDataBlob(RCCResourceLibrary &lib, qint64 offset,
    QString *errorMessage)
{
    const bool text = lib.m_format == RCCResourceLibrary::C_Code;
    const bool pass1 = lib.m_format == RCCResourceLibrary::Pass1;
    const bool pass2 = lib.m_format == RCCResourceLibrary::Pass2;
    const bool binary = lib.m_format == RCCResourceLibrary::Binary;
    const bool python = lib.m_format == RCCResourceLibrary::Python_Code;

    //capture the offset
    m_dataOffset = offset;
    QByteArray data;

    if (!m_isEmpty) {
        //find the data to be written
        QFile file(m_fileInfo.absoluteFilePath());
        if (!file.open(QFile::ReadOnly)) {
            *errorMessage = msgOpenReadFailed(m_fileInfo.absoluteFilePath(), file.errorString());
            return 0;
        }

        data = file.readAll();
    }

    // Check if compression is useful for this file
    if (data.size() != 0) {
#if QT_CONFIG(zstd)
        if (m_compressAlgo == RCCResourceLibrary::CompressionAlgorithm::Best && !m_noZstd) {
            m_compressAlgo = RCCResourceLibrary::CompressionAlgorithm::Zstd;
            m_compressLevel = 19;   // not ZSTD_maxCLevel(), as 20+ are experimental
        }
        if (m_compressAlgo == RCCResourceLibrary::CompressionAlgorithm::Zstd && !m_noZstd) {
            if (lib.m_zstdCCtx == nullptr)
                lib.m_zstdCCtx = ZSTD_createCCtx();
            qsizetype size = data.size();
            size = ZSTD_COMPRESSBOUND(size);

            int compressLevel = m_compressLevel;
            if (compressLevel < 0)
                compressLevel = CONSTANT_ZSTDCOMPRESSLEVEL_CHECK;

            QByteArray compressed(size, Qt::Uninitialized);
            char *dst = const_cast<char *>(compressed.constData());
            size_t n = ZSTD_compressCCtx(lib.m_zstdCCtx, dst, size,
                                         data.constData(), data.size(),
                                         compressLevel);
            if (n * 100.0 < data.size() * 1.0 * (100 - m_compressThreshold) ) {
                // compressing is worth it
                if (m_compressLevel < 0) {
                    // heuristic compression, so recompress
                    n = ZSTD_compressCCtx(lib.m_zstdCCtx, dst, size,
                                          data.constData(), data.size(),
                                          CONSTANT_ZSTDCOMPRESSLEVEL_STORE);
                }
                if (ZSTD_isError(n)) {
                    QString msg = QString::fromLatin1("%1: error: compression with zstd failed: %2\n")
                            .arg(m_name, QString::fromUtf8(ZSTD_getErrorName(n)));
                    lib.m_errorDevice->write(msg.toUtf8());
                } else if (lib.verbose()) {
                    QString msg = QString::fromLatin1("%1: note: compressed using zstd (%2 -> %3)\n")
                            .arg(m_name).arg(data.size()).arg(n);
                    lib.m_errorDevice->write(msg.toUtf8());
                }

                lib.m_overallFlags |= CompressedZstd;
                m_flags |= CompressedZstd;
                data = std::move(compressed);
                data.truncate(n);
            } else if (lib.verbose()) {
                QString msg = QString::fromLatin1("%1: note: not compressed\n").arg(m_name);
                lib.m_errorDevice->write(msg.toUtf8());
            }
        }
#endif
#ifndef QT_NO_COMPRESS
        if (m_compressAlgo == RCCResourceLibrary::CompressionAlgorithm::Best) {
            m_compressAlgo = RCCResourceLibrary::CompressionAlgorithm::Zlib;
            m_compressLevel = 9;
        }
        if (m_compressAlgo == RCCResourceLibrary::CompressionAlgorithm::Zlib) {
            QByteArray compressed =
                    qCompress(reinterpret_cast<uchar *>(data.data()), data.size(), m_compressLevel);

            int compressRatio = int(100.0 * (data.size() - compressed.size()) / data.size());
            if (compressRatio >= m_compressThreshold) {
                if (lib.verbose()) {
                    QString msg = QString::fromLatin1("%1: note: compressed using zlib (%2 -> %3)\n")
                            .arg(m_name).arg(data.size()).arg(compressed.size());
                    lib.m_errorDevice->write(msg.toUtf8());
                }
                data = std::move(compressed);
                lib.m_overallFlags |= Compressed;
                m_flags |= Compressed;
            } else if (lib.verbose()) {
                QString msg = QString::fromLatin1("%1: note: not compressed\n").arg(m_name);
                lib.m_errorDevice->write(msg.toUtf8());
            }
        }
#endif // QT_NO_COMPRESS
    }

    // some info
    if (text || pass1) {
        lib.writeString("  // ");
        lib.writeByteArray(m_fileInfo.absoluteFilePath().toLocal8Bit());
        lib.writeString("\n  ");
    }

    // write the length
    if (text || binary || pass2 || python)
        lib.writeNumber4(data.size());
    if (text || pass1)
        lib.writeString("\n  ");
    else if (python)
        lib.writeString("\\\n");
    offset += 4;

    // write the payload
    const char *p = data.constData();
    if (text || python) {
        for (int i = data.size(), j = 0; --i >= 0; --j) {
            lib.writeHex(*p++);
            if (j == 0) {
                if (text)
                    lib.writeString("\n  ");
                else
                    lib.writeString("\\\n");
                j = 16;
            }
        }
    } else if (binary || pass2) {
        lib.writeByteArray(data);
    }
    offset += data.size();

    // done
    if (text || pass1)
        lib.writeString("\n  ");
    else if (python)
        lib.writeString("\\\n");

    return offset;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 365, as local:rcc.cpp:RCCFileInfo::writeDataName
inline qint64 RCCFileInfo::writeDataName(RCCResourceLibrary &lib, qint64 offset)
{
    const bool text = lib.m_format == RCCResourceLibrary::C_Code;
    const bool pass1 = lib.m_format == RCCResourceLibrary::Pass1;
    const bool python = lib.m_format == RCCResourceLibrary::Python_Code;

    // capture the offset
    m_nameOffset = offset;

    // some info
    if (text || pass1) {
        lib.writeString("  // ");
        lib.writeByteArray(m_name.toLocal8Bit());
        lib.writeString("\n  ");
    }

    // write the length
    lib.writeNumber2(m_name.size());
    if (text || pass1)
        lib.writeString("\n  ");
    else if (python)
        lib.writeString("\\\n");
    offset += 2;

    // write the hash
    lib.writeNumber4(qt_hash(m_name));
    if (text || pass1)
        lib.writeString("\n  ");
    else if (python)
        lib.writeString("\\\n");
    offset += 4;

    // write the m_name
    const QChar *unicode = m_name.unicode();
    for (int i = 0; i < m_name.size(); ++i) {
        lib.writeNumber2(unicode[i].unicode());
        if ((text || pass1) && i % 16 == 0)
            lib.writeString("\n  ");
        else if (python && i % 16 == 0)
            lib.writeString("\\\n");
    }
    offset += m_name.size()*2;

    // done
    if (text || pass1)
        lib.writeString("\n  ");
    else if (python)
        lib.writeString("\\\n");

    return offset;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 469, as local:rcc.cpp:RCCXmlTag
enum RCCXmlTag {
    RccTag,
    ResourceTag,
    FileTag
};

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 476, as local:rcc.cpp:parseBoolean
static bool parseBoolean(QStringView value, QString *errorMsg)
{
    if (value.compare("true"_L1, Qt::CaseInsensitive) == 0)
        return true;
    if (value.compare("false"_L1, Qt::CaseInsensitive) == 0)
        return false;

    *errorMsg = QString::fromLatin1("Invalid value for boolean attribute: '%1'").arg(value);
    return false;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 844, as local:rcc.cpp:resourceDataFileMapRecursion
static void resourceDataFileMapRecursion(const RCCFileInfo *m_root, const QString &path, RCCResourceLibrary::ResourceDataFileMap &m)
{
    const QChar slash = u'/';
    const auto cend = m_root->m_children.constEnd();
    for (auto it = m_root->m_children.constBegin(); it != cend; ++it) {
        const RCCFileInfo *child = it.value();
        const QString childName = path + slash + child->m_name;
        if (child->m_flags & RCCFileInfo::Directory) {
            resourceDataFileMapRecursion(child, childName, m);
        } else {
            m.insert(childName, child->m_fileInfo.filePath());
        }
    }
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 994, as local:rcc.cpp:hexDigits
static const char hexDigits[] = "0123456789abcdef";

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 1241, as local:rcc.cpp:qt_rcc_compare_hash
struct qt_rcc_compare_hash
{
    typedef bool result_type;
    result_type operator()(const RCCFileInfo *left, const RCCFileInfo *right) const
    {
        return qt_hash(left->m_name) < qt_hash(right->m_name);
    }
};

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 424, as _ZN18RCCResourceLibrary7StringsC1Ev
inline RCCResourceLibrary::Strings::Strings() :
   TAG_RCC("RCC"_L1),
   TAG_RESOURCE("qresource"_L1),
   TAG_FILE("file"_L1),
   ATTRIBUTE_LANG("lang"_L1),
   ATTRIBUTE_PREFIX("prefix"_L1),
   ATTRIBUTE_ALIAS("alias"_L1),
   ATTRIBUTE_EMPTY("empty"_L1),
   ATTRIBUTE_THRESHOLD("threshold"_L1),
   ATTRIBUTE_COMPRESS("compress"_L1),
   ATTRIBUTE_COMPRESSALGO(QStringLiteral("compression-algorithm"))
{
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 719, as _ZN18RCCResourceLibrary7addFileERK7QString11RCCFileInfo
inline bool RCCResourceLibrary::addFile(const QString &alias, RCCFileInfo file)
{
    Q_ASSERT(m_errorDevice);
    if (file.m_fileInfo.size() > 0xffffffff) {
        const QString msg = QString::fromLatin1("File too big: %1\n").arg(file.m_fileInfo.absoluteFilePath());
        m_errorDevice->write(msg.toUtf8());
        return false;
    }
    if (!m_root) {
        m_root = new RCCFileInfo{};
        m_root->m_flags = RCCFileInfo::Directory;
    }

    RCCFileInfo *parent = m_root;
    const QStringList nodes = alias.split(u'/');
    for (int i = 1; i < nodes.size()-1; ++i) {
        const QString node = nodes.at(i);
        if (node.isEmpty())
            continue;
        if (!parent->m_children.contains(node)) {
            RCCFileInfo *s = new RCCFileInfo{};
            s->m_name = node;
            s->m_flags = RCCFileInfo::Directory;
            s->m_parent = parent;
            parent->m_children.insert(node, s);
            parent = s;
        } else {
            parent = *parent->m_children.constFind(node);
        }
    }

    const QString filename = nodes.at(nodes.size()-1);
    RCCFileInfo *s = new RCCFileInfo(std::move(file));
    s->m_parent = parent;
    auto cbegin = parent->m_children.constFind(filename);
    auto cend = parent->m_children.constEnd();
    for (auto it = cbegin; it != cend; ++it) {
        if (it.key() == filename && it.value()->m_language == s->m_language &&
            it.value()->m_territory == s->m_territory) {
            for (const QString &name : std::as_const(m_fileNames)) {
                qWarning("%s: Warning: potential duplicate alias detected: '%s'",
                qPrintable(name), qPrintable(filename));
            }
            break;
        }
    }
    parent->m_children.insert(filename, s);
    return true;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 438, as _ZN18RCCResourceLibraryC1Eh
inline RCCResourceLibrary::RCCResourceLibrary(quint8 formatVersion)
  : m_root(nullptr),
    m_format(C_Code),
    m_verbose(false),
    m_compressionAlgo(CompressionAlgorithm::Best),
    m_compressLevel(CONSTANT_COMPRESSLEVEL_DEFAULT),
    m_compressThreshold(CONSTANT_COMPRESSTHRESHOLD_DEFAULT),
    m_treeOffset(0),
    m_namesOffset(0),
    m_dataOffset(0),
    m_overallFlags(0),
    m_useNameSpace(CONSTANT_USENAMESPACE),
    m_errorDevice(nullptr),
    m_outDevice(nullptr),
    m_formatVersion(formatVersion),
    m_noZstd(false)
{
    m_out.reserve(30 * 1000 * 1000);
#if QT_CONFIG(zstd)
    m_zstdCCtx = nullptr;
#endif
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 461, as _ZN18RCCResourceLibraryD1Ev
inline RCCResourceLibrary::~RCCResourceLibrary()
{
    delete m_root;
#if QT_CONFIG(zstd)
    ZSTD_freeCCtx(m_zstdCCtx);
#endif
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 916, as _ZN18RCCResourceLibrary6outputER9QIODeviceS1_S1_
inline bool RCCResourceLibrary::output(QIODevice &outDevice, QIODevice &tempDevice, QIODevice &errorDevice)
{
    m_errorDevice = &errorDevice;

    if (m_format == Pass2) {
        const char pattern[] = { 'Q', 'R', 'C', '_', 'D', 'A', 'T', 'A' };
        bool foundSignature = false;

        while (true) {
            char c;
            for (int i = 0; i < 8; ) {
                if (!tempDevice.getChar(&c)) {
                    if (foundSignature)
                        return true;
                    m_errorDevice->write("No data signature found\n");
                    return false;
                }

                if (c != pattern[i]) {
                    for (int k = 0; k < i; ++k)
                        outDevice.putChar(pattern[k]);
                    i = 0;
                }

                if (c == pattern[i]) {
                    ++i;
                } else {
                    outDevice.putChar(c);
                }
            }

            m_outDevice = &outDevice;
            quint64 start = outDevice.pos();
            writeDataBlobs();
            quint64 len = outDevice.pos() - start;

            tempDevice.seek(tempDevice.pos() + len - 8);
            foundSignature = true;
        }
    }

    //write out
    if (m_verbose)
        m_errorDevice->write("Outputting code\n");
    if (!writeHeader()) {
        m_errorDevice->write("Could not write header\n");
        return false;
    }
    if (m_root) {
        if (!writeDataBlobs()) {
            m_errorDevice->write("Could not write data blobs.\n");
            return false;
        }
        if (!writeDataNames()) {
            m_errorDevice->write("Could not write file names\n");
            return false;
        }
        if (!writeDataStructure()) {
            m_errorDevice->write("Could not write data tree\n");
            return false;
        }
    }
    if (!writeInitializer()) {
        m_errorDevice->write("Could not write footer\n");
        return false;
    }
    outDevice.write(m_out.constData(), m_out.size());
    return true;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 780, as _ZN18RCCResourceLibrary9readFilesEbR9QIODevice
inline bool RCCResourceLibrary::readFiles(bool listMode, QIODevice &errorDevice)
{
    reset();
    m_errorDevice = &errorDevice;
    //read in data
    if (m_verbose) {
        const QString msg = QString::fromLatin1("Processing %1 files [listMode=%2]\n")
            .arg(m_fileNames.size()).arg(static_cast<int>(listMode));
        m_errorDevice->write(msg.toUtf8());
    }
    for (int i = 0; i < m_fileNames.size(); ++i) {
        QFile fileIn;
        QString fname = m_fileNames.at(i);
        QString pwd;
        if (fname == "-"_L1) {
            fname = "(stdin)"_L1;
            pwd = QDir::currentPath();
            fileIn.setFileName(fname);
            if (!fileIn.open(stdin, QIODevice::ReadOnly)) {
                m_errorDevice->write(msgOpenReadFailed(fname, fileIn.errorString()).toUtf8());
                return false;
            }
        } else {
            pwd = QFileInfo(fname).path();
            fileIn.setFileName(fname);
            if (!fileIn.open(QIODevice::ReadOnly)) {
                m_errorDevice->write(msgOpenReadFailed(fname, fileIn.errorString()).toUtf8());
                return false;
            }
        }
        if (m_verbose) {
            const QString msg = QString::fromLatin1("Interpreting %1\n").arg(fname);
            m_errorDevice->write(msg.toUtf8());
        }

        if (!interpretResourceFile(&fileIn, fname, std::move(pwd), listMode))
            return false;
    }
    return true;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 821, as _ZNK18RCCResourceLibrary9dataFilesEv
inline QStringList RCCResourceLibrary::dataFiles() const
{
    QStringList ret;
    QStack<RCCFileInfo*> pending;

    if (!m_root)
        return ret;
    pending.push(m_root);
    while (!pending.isEmpty()) {
        RCCFileInfo *file = pending.pop();
        for (auto it = file->m_children.begin();
            it != file->m_children.end(); ++it) {
            RCCFileInfo *child = it.value();
            if (child->m_flags & RCCFileInfo::Directory)
                pending.push(child);
            else
                ret.append(child->m_fileInfo.filePath());
        }
    }
    return ret;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 859, as _ZNK18RCCResourceLibrary19resourceDataFileMapEv
inline RCCResourceLibrary::ResourceDataFileMap RCCResourceLibrary::resourceDataFileMap() const
{
    ResourceDataFileMap rc;
    if (m_root)
        resourceDataFileMapRecursion(m_root, QString(u':'),  rc);
    return rc;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 867, as _ZN18RCCResourceLibrary25parseCompressionAlgorithmE11QStringViewP7QString
inline RCCResourceLibrary::CompressionAlgorithm RCCResourceLibrary::parseCompressionAlgorithm(QStringView value, QString *errorMsg)
{
    if (value == "best"_L1)
        return CompressionAlgorithm::Best;
    if (value == "zlib"_L1) {
#ifdef QT_NO_COMPRESS
        *errorMsg = "zlib support not compiled in"_L1;
#else
        return CompressionAlgorithm::Zlib;
#endif
    } else if (value == "zstd"_L1) {
#if QT_CONFIG(zstd)
        return CompressionAlgorithm::Zstd;
#else
        *errorMsg = "Zstandard support not compiled in"_L1;
#endif
    } else if (value != "none"_L1) {
        *errorMsg = QString::fromLatin1("Unknown compression algorithm '%1'").arg(value);
    }

    return CompressionAlgorithm::None;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 890, as _ZN18RCCResourceLibrary21parseCompressionLevelENS_20CompressionAlgorithmERK7QStringPS1_
inline int RCCResourceLibrary::parseCompressionLevel(CompressionAlgorithm algo, const QString &level, QString *errorMsg)
{
    bool ok;
    int c = level.toInt(&ok);
    if (ok) {
        switch (algo) {
        case CompressionAlgorithm::None:
        case CompressionAlgorithm::Best:
            return 0;
        case CompressionAlgorithm::Zlib:
            if (c >= 1 && c <= 9)
                return c;
            break;
        case CompressionAlgorithm::Zstd:
#if QT_CONFIG(zstd)
            if (c >= 0 && c <= ZSTD_maxCLevel())
                return c;
#endif
            break;
        }
    }

    *errorMsg = QString::fromLatin1("invalid compression level '%1'").arg(level);
    return 0;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 487, as _ZN18RCCResourceLibrary21interpretResourceFileEP9QIODeviceRK7QStringS2_b
inline bool RCCResourceLibrary::interpretResourceFile(QIODevice *inputDevice,
    const QString &fname, QString currentPath, bool listMode)
{
    Q_ASSERT(m_errorDevice);
    const QChar slash = u'/';
    if (!currentPath.isEmpty() && !currentPath.endsWith(slash))
        currentPath += slash;

    QXmlStreamReader reader(inputDevice);
    QStack<RCCXmlTag> tokens;

    QString prefix;
    QLocale::Language language = QLocale::c().language();
    QLocale::Territory territory = QLocale::c().territory();
    QString alias;
    bool empty = false;
    auto compressAlgo = m_compressionAlgo;
    int compressLevel = m_compressLevel;
    int compressThreshold = m_compressThreshold;

    while (!reader.atEnd()) {
        QXmlStreamReader::TokenType t = reader.readNext();
        switch (t) {
        case QXmlStreamReader::StartElement:
            if (reader.name() == m_strings.TAG_RCC) {
                if (!tokens.isEmpty())
                    reader.raiseError("expected <RCC> tag"_L1);
                else
                    tokens.push(RccTag);
            } else if (reader.name() == m_strings.TAG_RESOURCE) {
                if (tokens.isEmpty() || tokens.top() != RccTag) {
                    reader.raiseError("unexpected <RESOURCE> tag"_L1);
                } else {
                    tokens.push(ResourceTag);

                    QXmlStreamAttributes attributes = reader.attributes();
                    language = QLocale::c().language();
                    territory = QLocale::c().territory();

                    if (attributes.hasAttribute(m_strings.ATTRIBUTE_LANG)) {
                        QString attribute = attributes.value(m_strings.ATTRIBUTE_LANG).toString();
                        QLocale lang = QLocale(attribute);
                        language = lang.language();
                        if (2 == attribute.size()) {
                            // Language only
                            territory = QLocale::AnyTerritory;
                        } else {
                            territory = lang.territory();
                        }
                    }

                    prefix.clear();
                    if (attributes.hasAttribute(m_strings.ATTRIBUTE_PREFIX))
                        prefix = attributes.value(m_strings.ATTRIBUTE_PREFIX).toString();
                    if (!prefix.startsWith(slash))
                        prefix.prepend(slash);
                    if (!prefix.endsWith(slash))
                        prefix += slash;
                }
            } else if (reader.name() == m_strings.TAG_FILE) {
                if (tokens.isEmpty() || tokens.top() != ResourceTag) {
                    reader.raiseError("unexpected <FILE> tag"_L1);
                } else {
                    tokens.push(FileTag);

                    QXmlStreamAttributes attributes = reader.attributes();
                    alias.clear();
                    if (attributes.hasAttribute(m_strings.ATTRIBUTE_ALIAS))
                        alias = attributes.value(m_strings.ATTRIBUTE_ALIAS).toString();

                    compressAlgo = m_compressionAlgo;
                    compressLevel = m_compressLevel;
                    compressThreshold = m_compressThreshold;

                    QString errorString;
                    if (attributes.hasAttribute(m_strings.ATTRIBUTE_EMPTY))
                        empty = parseBoolean(attributes.value(m_strings.ATTRIBUTE_EMPTY), &errorString);
                    else
                        empty = false;

                    if (attributes.hasAttribute(m_strings.ATTRIBUTE_COMPRESSALGO))
                        compressAlgo = parseCompressionAlgorithm(attributes.value(m_strings.ATTRIBUTE_COMPRESSALGO), &errorString);
                    if (errorString.isEmpty() && attributes.hasAttribute(m_strings.ATTRIBUTE_COMPRESS)) {
                        QString value = attributes.value(m_strings.ATTRIBUTE_COMPRESS).toString();
                        compressLevel = parseCompressionLevel(compressAlgo, value, &errorString);
                    }

                    // Special case for -no-compress
                    if (m_compressLevel == -2)
                        compressAlgo = CompressionAlgorithm::None;

                    if (attributes.hasAttribute(m_strings.ATTRIBUTE_THRESHOLD))
                        compressThreshold = attributes.value(m_strings.ATTRIBUTE_THRESHOLD).toString().toInt();

                    if (!errorString.isEmpty())
                        reader.raiseError(errorString);
                }
            } else {
                reader.raiseError("unexpected tag: %1"_L1.arg(reader.name().toString()));
            }
            break;

        case QXmlStreamReader::EndElement:
            if (reader.name() == m_strings.TAG_RCC) {
                if (!tokens.isEmpty() && tokens.top() == RccTag)
                    tokens.pop();
                else
                    reader.raiseError("unexpected closing tag"_L1);
            } else if (reader.name() == m_strings.TAG_RESOURCE) {
                if (!tokens.isEmpty() && tokens.top() == ResourceTag)
                    tokens.pop();
                else
                    reader.raiseError("unexpected closing tag"_L1);
            } else if (reader.name() == m_strings.TAG_FILE) {
                if (!tokens.isEmpty() && tokens.top() == FileTag)
                    tokens.pop();
                else
                    reader.raiseError("unexpected closing tag"_L1);
            }
            break;

        case QXmlStreamReader::Characters:
            if (reader.isWhitespace())
                break;
            if (tokens.isEmpty() || tokens.top() != FileTag) {
                reader.raiseError("unexpected text"_L1);
            } else {
                QString fileName = reader.text().toString();
                if (fileName.isEmpty()) {
                    const QString msg = QString::fromLatin1("RCC: Warning: Null node in XML of '%1'\n").arg(fname);
                    m_errorDevice->write(msg.toUtf8());
                }

                if (alias.isNull())
                    alias = fileName;

                alias = QDir::cleanPath(alias);
                while (alias.startsWith("../"_L1))
                    alias.remove(0, 3);
                alias = QDir::cleanPath(m_resourceRoot) + prefix + alias;

                QString absFileName = fileName;
                if (QDir::isRelativePath(absFileName))
                    absFileName.prepend(currentPath);
                QFileInfo file(absFileName);
                if (file.isDir()) {
                    QDir dir(file.filePath());
                    if (!alias.endsWith(slash))
                        alias += slash;

                    QStringList filePaths;
                    QDirIterator it(dir, QDirIterator::FollowSymlinks|QDirIterator::Subdirectories);
                    while (it.hasNext()) {
                        it.next();
                        if (it.fileName() == "."_L1 || it.fileName() == ".."_L1)
                            continue;
                        filePaths.append(it.filePath());
                    }

                    // make rcc output deterministic
                    std::sort(filePaths.begin(), filePaths.end());

                    for (const QString &filePath : filePaths) {
                        QFileInfo child(filePath);
                        const bool arc =
                                addFile(alias + child.fileName(),
                                        RCCFileInfo(child.fileName(), child, language, territory,
                                                    child.isDir() ? RCCFileInfo::Directory
                                                                  : RCCFileInfo::NoFlags,
                                                    compressAlgo, compressLevel, compressThreshold,
                                                    m_noZstd, empty));
                        if (!arc)
                            m_failedResources.push_back(child.fileName());
                    }
                } else if (listMode || file.isFile()) {
                    const bool arc =
                        addFile(alias,
                                RCCFileInfo(alias.section(slash, -1),
                                            file,
                                            language,
                                            territory,
                                            RCCFileInfo::NoFlags,
                                            compressAlgo,
                                            compressLevel,
                                            compressThreshold,
                                            m_noZstd, empty)
                                );
                    if (!arc)
                        m_failedResources.push_back(absFileName);
                } else if (file.exists()) {
                    m_failedResources.push_back(absFileName);
                    const QString msg = QString::fromLatin1("RCC: Error in '%1': Entry '%2' is neither a file nor a directory\n")
                                        .arg(fname, fileName);
                    m_errorDevice->write(msg.toUtf8());
                    return false;
                } else {
                    m_failedResources.push_back(absFileName);
                    const QString msg = QString::fromLatin1("RCC: Error in '%1': Cannot find file '%2'\n")
                                        .arg(fname, fileName);
                    m_errorDevice->write(msg.toUtf8());
                    return false;
                }
            }
            break;

        default:
            break;
        }
    }

    if (reader.hasError()) {
        int errorLine = reader.lineNumber();
        int errorColumn = reader.columnNumber();
        QString errorMessage = reader.errorString();
        QString msg = QString::fromLatin1("RCC Parse Error: '%1' Line: %2 Column: %3 [%4]\n").arg(fname).arg(errorLine).arg(errorColumn).arg(errorMessage);
        m_errorDevice->write(msg.toUtf8());
        return false;
    }

    if (m_root == nullptr) {
        const QString msg = QString::fromLatin1("RCC: Warning: No resources in '%1'.\n").arg(fname);
        m_errorDevice->write(msg.toUtf8());
        if (!listMode && m_format == Binary) {
            // create dummy entry, otherwise loading with QResource will crash
            m_root = new RCCFileInfo{};
            m_root->m_flags = RCCFileInfo::Directory;
        }
    }

    return true;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 1089, as _ZN18RCCResourceLibrary11writeHeaderEv
inline bool RCCResourceLibrary::writeHeader()
{
    switch (m_format) {
    case C_Code:
    case Pass1:
        writeString("/****************************************************************************\n");
        writeString("** Resource object code\n");
        writeString("**\n");
        writeString("** Created by: The Resource Compiler for Qt version ");
        writeByteArray(QT_VERSION_STR);
        writeString("\n**\n");
        writeString("** WARNING! All changes made in this file will be lost!\n");
        writeString( "*****************************************************************************/\n\n");
        break;
    case Python_Code:
        writeString("# Resource object code (Python 3)\n");
        writeString("# Created by: object code\n");
        writeString("# Created by: The Resource Compiler for Qt version ");
        writeByteArray(QT_VERSION_STR);
        writeString("\n");
        writeString("# WARNING! All changes made in this file will be lost!\n\n");
        writeString("from PySide");
        writeByteArray(QByteArray::number(QT_VERSION_MAJOR));
        writeString(" import QtCore\n\n");
        break;
    case Binary:
        writeString("qres");
        writeNumber4(0);
        writeNumber4(0);
        writeNumber4(0);
        writeNumber4(0);
        if (m_formatVersion >= 3)
            writeNumber4(m_overallFlags);
        break;
    default:
        break;
    }
    return true;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 1129, as _ZN18RCCResourceLibrary14writeDataBlobsEv
inline bool RCCResourceLibrary::writeDataBlobs()
{
    Q_ASSERT(m_errorDevice);
    switch (m_format) {
    case C_Code:
        writeString("static const unsigned char qt_resource_data[] = {\n");
        break;
    case Python_Code:
        writeString("qt_resource_data = b\"\\\n");
        break;
    case Binary:
        m_dataOffset = m_out.size();
        break;
    default:
        break;
    }

    if (!m_root)
        return false;

    QStack<RCCFileInfo*> pending;
    pending.push(m_root);
    qint64 offset = 0;
    QString errorMessage;
    while (!pending.isEmpty()) {
        RCCFileInfo *file = pending.pop();
        for (auto it = file->m_children.cbegin(); it != file->m_children.cend(); ++it) {
            RCCFileInfo *child = it.value();
            if (child->m_flags & RCCFileInfo::Directory)
                pending.push(child);
            else {
                offset = child->writeDataBlob(*this, offset, &errorMessage);
                if (offset == 0) {
                    m_errorDevice->write(errorMessage.toUtf8());
                    return false;
                }
            }
        }
    }
    switch (m_format) {
    case C_Code:
        writeString("\n};\n\n");
        break;
    case Python_Code:
        writeString("\"\n\n");
        break;
    case Pass1:
        if (offset < 8)
            offset = 8;
        writeString("\nstatic const unsigned char qt_resource_data[");
        writeByteArray(QByteArray::number(offset));
        writeString("] = { 'Q', 'R', 'C', '_', 'D', 'A', 'T', 'A' };\n\n");
        break;
    default:
        break;
    }
    return true;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 1188, as _ZN18RCCResourceLibrary14writeDataNamesEv
inline bool RCCResourceLibrary::writeDataNames()
{
    switch (m_format) {
    case C_Code:
    case Pass1:
        writeString("static const unsigned char qt_resource_name[] = {\n");
        break;
    case Python_Code:
        writeString("qt_resource_name = b\"\\\n");
        break;
    case Binary:
        m_namesOffset = m_out.size();
        break;
    default:
        break;
    }

    QHash<QString, int> names;
    QStack<RCCFileInfo*> pending;

    if (!m_root)
        return false;

    pending.push(m_root);
    qint64 offset = 0;
    while (!pending.isEmpty()) {
        RCCFileInfo *file = pending.pop();
        for (auto it = file->m_children.cbegin(); it != file->m_children.cend(); ++it) {
            RCCFileInfo *child = it.value();
            if (child->m_flags & RCCFileInfo::Directory)
                pending.push(child);
            if (names.contains(child->m_name)) {
                child->m_nameOffset = names.value(child->m_name);
            } else {
                names.insert(child->m_name, offset);
                offset = child->writeDataName(*this, offset);
            }
        }
    }
    switch (m_format) {
    case C_Code:
    case Pass1:
        writeString("\n};\n\n");
        break;
    case Python_Code:
        writeString("\"\n\n");
        break;
    default:
        break;
    }
    return true;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 1250, as _ZN18RCCResourceLibrary18writeDataStructureEv
inline bool RCCResourceLibrary::writeDataStructure()
{
    switch (m_format) {
    case C_Code:
    case Pass1:
        writeString("static const unsigned char qt_resource_struct[] = {\n");
        break;
    case Python_Code:
        writeString("qt_resource_struct = b\"\\\n");
        break;
    case Binary:
        m_treeOffset = m_out.size();
        break;
    default:
        break;
    }

    QStack<RCCFileInfo*> pending;

    if (!m_root)
        return false;

    //calculate the child offsets (flat)
    pending.push(m_root);
    int offset = 1;
    while (!pending.isEmpty()) {
        RCCFileInfo *file = pending.pop();
        file->m_childOffset = offset;

        //sort by hash value for binary lookup
        QList<RCCFileInfo*> m_children = file->m_children.values();
        std::sort(m_children.begin(), m_children.end(), qt_rcc_compare_hash());

        //write out the actual data now
        for (int i = 0; i < m_children.size(); ++i) {
            RCCFileInfo *child = m_children.at(i);
            ++offset;
            if (child->m_flags & RCCFileInfo::Directory)
                pending.push(child);
        }
    }

    //write out the structure (ie iterate again!)
    pending.push(m_root);
    m_root->writeDataInfo(*this);
    while (!pending.isEmpty()) {
        RCCFileInfo *file = pending.pop();

        //sort by hash value for binary lookup
        QList<RCCFileInfo*> m_children = file->m_children.values();
        std::sort(m_children.begin(), m_children.end(), qt_rcc_compare_hash());

        //write out the actual data now
        for (int i = 0; i < m_children.size(); ++i) {
            RCCFileInfo *child = m_children.at(i);
            child->writeDataInfo(*this);
            if (child->m_flags & RCCFileInfo::Directory)
                pending.push(child);
        }
    }
    switch (m_format) {
    case C_Code:
    case Pass1:
        writeString("\n};\n\n");
        break;
    case Python_Code:
        writeString("\"\n\n");
        break;
    default:
        break;
    }

    return true;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 1347, as _ZN18RCCResourceLibrary16writeInitializerEv
inline bool RCCResourceLibrary::writeInitializer()
{
    if (m_format == C_Code || m_format == Pass1) {
        //write("\nQT_BEGIN_NAMESPACE\n");
        QString initNameStr = m_initName;
        if (!initNameStr.isEmpty()) {
            initNameStr.prepend(u'_');
            auto isAsciiLetterOrNumber = [] (QChar c) -> bool {
                ushort ch = c.unicode();
                return (ch >= '0' && ch <= '9') ||
                        (ch >= 'A' && ch <= 'Z') ||
                        (ch >= 'a' && ch <= 'z') ||
                        ch == '_';
            };
            for (QChar &c : initNameStr) {
                if (!isAsciiLetterOrNumber(c))
                    c = u'_';
            }
        }
        QByteArray initName = initNameStr.toLatin1();

        //init
        if (m_useNameSpace) {
            writeString("#ifdef QT_NAMESPACE\n"
                        "#  define QT_RCC_PREPEND_NAMESPACE(name) ::QT_NAMESPACE::name\n"
                        "#  define QT_RCC_MANGLE_NAMESPACE0(x) x\n"
                        "#  define QT_RCC_MANGLE_NAMESPACE1(a, b) a##_##b\n"
                        "#  define QT_RCC_MANGLE_NAMESPACE2(a, b) QT_RCC_MANGLE_NAMESPACE1(a,b)\n"
                        "#  define QT_RCC_MANGLE_NAMESPACE(name) QT_RCC_MANGLE_NAMESPACE2( \\\n"
                        "        QT_RCC_MANGLE_NAMESPACE0(name), QT_RCC_MANGLE_NAMESPACE0(QT_NAMESPACE))\n"
                        "#else\n"
                        "#   define QT_RCC_PREPEND_NAMESPACE(name) name\n"
                        "#   define QT_RCC_MANGLE_NAMESPACE(name) name\n"
                        "#endif\n\n");

            writeString("#ifdef QT_NAMESPACE\n"
                        "namespace QT_NAMESPACE {\n"
                        "#endif\n\n");
        }

        if (m_root) {
            writeString("bool qRegisterResourceData"
                "(int, const unsigned char *, "
                "const unsigned char *, const unsigned char *);\n");
            writeString("bool qUnregisterResourceData"
                "(int, const unsigned char *, "
                "const unsigned char *, const unsigned char *);\n\n");

            if (m_overallFlags & (RCCFileInfo::Compressed | RCCFileInfo::CompressedZstd)) {
                // use variable relocations with ELF and Mach-O
                writeString("#if defined(__ELF__) || defined(__APPLE__)\n");
                if (m_overallFlags & RCCFileInfo::Compressed) {
                    writeString("static inline unsigned char qResourceFeatureZlib()\n"
                                "{\n"
                                "    extern const unsigned char qt_resourceFeatureZlib;\n"
                                "    return qt_resourceFeatureZlib;\n"
                                "}\n");
                }
                if (m_overallFlags & RCCFileInfo::CompressedZstd) {
                    writeString("static inline unsigned char qResourceFeatureZstd()\n"
                                "{\n"
                                "    extern const unsigned char qt_resourceFeatureZstd;\n"
                                "    return qt_resourceFeatureZstd;\n"
                                "}\n");
                }
                writeString("#else\n");
                if (m_overallFlags & RCCFileInfo::Compressed)
                    writeString("unsigned char qResourceFeatureZlib();\n");
                if (m_overallFlags & RCCFileInfo::CompressedZstd)
                    writeString("unsigned char qResourceFeatureZstd();\n");
                writeString("#endif\n\n");
            }
        }

        if (m_useNameSpace)
            writeString("#ifdef QT_NAMESPACE\n}\n#endif\n\n");

        QByteArray initResources = "qInitResources";
        initResources += initName;

        // Work around -Wmissing-declarations warnings.
        writeString("int ");
        writeMangleNamespaceFunction(initResources);
        writeString("();\n");

        writeString("int ");
        writeMangleNamespaceFunction(initResources);
        writeString("()\n{\n");

        if (m_root) {
            writeString("    int version = ");
            writeDecimal(m_formatVersion);
            writeString(";\n    ");
            writeAddNamespaceFunction("qRegisterResourceData");
            writeString("\n        (version, qt_resource_struct, "
                        "qt_resource_name, qt_resource_data);\n");
        }
        writeString("    return 1;\n");
        writeString("}\n\n");

        //cleanup
        QByteArray cleanResources = "qCleanupResources";
        cleanResources += initName;

        // Work around -Wmissing-declarations warnings.
        writeString("int ");
        writeMangleNamespaceFunction(cleanResources);
        writeString("();\n");

        writeString("int ");
        writeMangleNamespaceFunction(cleanResources);
        writeString("()\n{\n");
        if (m_root) {
            writeString("    int version = ");
            writeDecimal(m_formatVersion);
            writeString(";\n    ");

            // ODR-use certain symbols from QtCore if we require optional features
            if (m_overallFlags & RCCFileInfo::Compressed) {
                writeString("version += ");
                writeAddNamespaceFunction("qResourceFeatureZlib()");
                writeString(";\n    ");
            }
            if (m_overallFlags & RCCFileInfo::CompressedZstd) {
                writeString("version += ");
                writeAddNamespaceFunction("qResourceFeatureZstd()");
                writeString(";\n    ");
            }

            writeAddNamespaceFunction("qUnregisterResourceData");
            writeString("\n       (version, qt_resource_struct, "
                      "qt_resource_name, qt_resource_data);\n");
        }
        writeString("    return 1;\n");
        writeString("}\n\n");

        // -Wexit-time-destructors was added to clang 3.0.0 in 2011.
        writeString("#ifdef __clang__\n"
                    "#   pragma clang diagnostic push\n"
                    "#   pragma clang diagnostic ignored \"-Wexit-time-destructors\"\n"
                    "#endif\n\n");

        writeString("namespace {\n"
                    "   struct initializer {\n");

        if (m_useNameSpace) {
            writeByteArray("       initializer() { QT_RCC_MANGLE_NAMESPACE(" + initResources + ")(); }\n"
                           "       ~initializer() { QT_RCC_MANGLE_NAMESPACE(" + cleanResources + ")(); }\n");
        } else {
            writeByteArray("       initializer() { " + initResources + "(); }\n"
                           "       ~initializer() { " + cleanResources + "(); }\n");
        }
        writeString("   } dummy;\n"
                    "}\n\n");

        writeString("#ifdef __clang__\n"
                    "#   pragma clang diagnostic pop\n"
                    "#endif\n");


    } else if (m_format == Binary) {
        int i = 4;
        char *p = m_out.data();
        p[i++] = 0;
        p[i++] = 0;
        p[i++] = 0;
        p[i++] = m_formatVersion;

        p[i++] = (m_treeOffset >> 24) & 0xff;
        p[i++] = (m_treeOffset >> 16) & 0xff;
        p[i++] = (m_treeOffset >>  8) & 0xff;
        p[i++] = (m_treeOffset >>  0) & 0xff;

        p[i++] = (m_dataOffset >> 24) & 0xff;
        p[i++] = (m_dataOffset >> 16) & 0xff;
        p[i++] = (m_dataOffset >>  8) & 0xff;
        p[i++] = (m_dataOffset >>  0) & 0xff;

        p[i++] = (m_namesOffset >> 24) & 0xff;
        p[i++] = (m_namesOffset >> 16) & 0xff;
        p[i++] = (m_namesOffset >>  8) & 0xff;
        p[i++] = (m_namesOffset >>  0) & 0xff;

        if (m_formatVersion >= 3) {
            p[i++] = (m_overallFlags >> 24) & 0xff;
            p[i++] = (m_overallFlags >> 16) & 0xff;
            p[i++] = (m_overallFlags >>  8) & 0xff;
            p[i++] = (m_overallFlags >>  0) & 0xff;
        }
    } else if (m_format == Python_Code) {
        writeString("def qInitResources():\n");
        writeString("    QtCore.qRegisterResourceData(0x");
        write2HexDigits(m_formatVersion);
        writeString(", qt_resource_struct, qt_resource_name, qt_resource_data)\n\n");
        writeString("def qCleanupResources():\n");
        writeString("    QtCore.qUnregisterResourceData(0x");
        write2HexDigits(m_formatVersion);
        writeString(", qt_resource_struct, qt_resource_name, qt_resource_data)\n\n");
        writeString("qInitResources()\n");
    }
    return true;
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 1002, as _ZN18RCCResourceLibrary8writeHexEh
inline void RCCResourceLibrary::writeHex(quint8 tmp)
{
    switch (m_format) {
    case RCCResourceLibrary::Python_Code:
        if (tmp >= 32 && tmp < 127 && tmp != '"' && tmp != '\\') {
            writeChar(char(tmp));
        } else {
            writeChar('\\');
            writeChar('x');
            write2HexDigits(tmp);
        }
        break;
    default:
        writeChar('0');
        writeChar('x');
        if (tmp < 16)
            writeChar(hexDigits[tmp]);
        else
            write2HexDigits(tmp);
        writeChar(',');
        break;
    }
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 996, as _ZN18RCCResourceLibrary15write2HexDigitsEh
inline void RCCResourceLibrary::write2HexDigits(quint8 number)
{
    writeChar(hexDigits[number >> 4]);
    writeChar(hexDigits[number & 0xf]);
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 1026, as _ZN18RCCResourceLibrary12writeNumber2Et
inline void RCCResourceLibrary::writeNumber2(quint16 number)
{
    if (m_format == RCCResourceLibrary::Binary) {
        writeChar(number >> 8);
        writeChar(number);
    } else {
        writeHex(number >> 8);
        writeHex(number);
    }
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 1037, as _ZN18RCCResourceLibrary12writeNumber4Ej
inline void RCCResourceLibrary::writeNumber4(quint32 number)
{
    if (m_format == RCCResourceLibrary::Pass2) {
        m_outDevice->putChar(char(number >> 24));
        m_outDevice->putChar(char(number >> 16));
        m_outDevice->putChar(char(number >> 8));
        m_outDevice->putChar(char(number));
    } else if (m_format == RCCResourceLibrary::Binary) {
        writeChar(number >> 24);
        writeChar(number >> 16);
        writeChar(number >> 8);
        writeChar(number);
    } else {
        writeHex(number >> 24);
        writeHex(number >> 16);
        writeHex(number >> 8);
        writeHex(number);
    }
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 1057, as _ZN18RCCResourceLibrary12writeNumber8Ey
inline void RCCResourceLibrary::writeNumber8(quint64 number)
{
    if (m_format == RCCResourceLibrary::Pass2) {
        m_outDevice->putChar(char(number >> 56));
        m_outDevice->putChar(char(number >> 48));
        m_outDevice->putChar(char(number >> 40));
        m_outDevice->putChar(char(number >> 32));
        m_outDevice->putChar(char(number >> 24));
        m_outDevice->putChar(char(number >> 16));
        m_outDevice->putChar(char(number >> 8));
        m_outDevice->putChar(char(number));
    } else if (m_format == RCCResourceLibrary::Binary) {
        writeChar(number >> 56);
        writeChar(number >> 48);
        writeChar(number >> 40);
        writeChar(number >> 32);
        writeChar(number >> 24);
        writeChar(number >> 16);
        writeChar(number >> 8);
        writeChar(number);
    } else {
        writeHex(number >> 56);
        writeHex(number >> 48);
        writeHex(number >> 40);
        writeHex(number >> 32);
        writeHex(number >> 24);
        writeHex(number >> 16);
        writeHex(number >> 8);
        writeHex(number);
    }
}

//  -----------------------------------------------------------------------

//  RCCResourceLibrary::RCCResourceLibrary(quint8 formatVersion)
extern "C" Q_DECL_EXPORT
RCCResourceLibrary *ritual_ZN18RCCResourceLibraryC1Eh(quint8 formatVersion) {
  return new RCCResourceLibrary(formatVersion);
}

//  bool RCCResourceLibrary::output(QIODevice &outDevice, QIODevice
//      &tempDevice, QIODevice &errorDevice)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18RCCResourceLibrary6outputER9QIODeviceS1_S1_(
    RCCResourceLibrary *self,
    QIODevice *outDevice,
    QIODevice *tempDevice,
    QIODevice *errorDevice) {
  return self->output(*outDevice, *tempDevice, *errorDevice);
}

//  bool RCCResourceLibrary::readFiles(bool listMode, QIODevice &errorDevice)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18RCCResourceLibrary9readFilesEbR9QIODevice(
    RCCResourceLibrary *self,
    bool listMode,
    QIODevice *errorDevice) {
  return self->readFiles(listMode, *errorDevice);
}

//  QStringList RCCResourceLibrary::dataFiles() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18RCCResourceLibrary9dataFilesEv(
    const RCCResourceLibrary *self) {
  return new QList<QString>(self->dataFiles());
}

//  CompressionAlgorithm
//      RCCResourceLibrary::parseCompressionAlgorithm(QStringView algo,
//      QString *errorMsg)
extern "C" Q_DECL_EXPORT
RCCResourceLibrary::CompressionAlgorithm ritual_ZN18RCCResourceLibrary25parseCompressionAlgorithmE11QStringViewP7QString(
    const QString *algo,
    QString *errorMsg) {
  return RCCResourceLibrary::parseCompressionAlgorithm(
      QStringView(*algo),
      errorMsg);
}

//  int RCCResourceLibrary::parseCompressionLevel(CompressionAlgorithm algo,
//      const QString &level, QString *errorMsg)
extern "C" Q_DECL_EXPORT
int ritual_ZN18RCCResourceLibrary21parseCompressionLevelENS_20CompressionAlgorithmERK7QStringPS1_(
    RCCResourceLibrary::CompressionAlgorithm algo,
    const QString *level,
    QString *errorMsg) {
  return RCCResourceLibrary::parseCompressionLevel(algo, *level, errorMsg);
}

//  bool RCCResourceLibrary::interpretResourceFile(QIODevice *inputDevice,
//      const QString &file, QString currentPath, bool listMode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18RCCResourceLibrary21interpretResourceFileEP9QIODeviceRK7QStringS2_b(
    RCCResourceLibrary *self,
    QIODevice *inputDevice,
    const QString *file,
    const QString *currentPath,
    bool listMode) {
  return self->interpretResourceFile(
      inputDevice,
      *file,
      *currentPath,
      listMode);
}

//  bool RCCResourceLibrary::writeHeader()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18RCCResourceLibrary11writeHeaderEv(RCCResourceLibrary *self) {
  return self->writeHeader();
}

//  bool RCCResourceLibrary::writeDataBlobs()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18RCCResourceLibrary14writeDataBlobsEv(
    RCCResourceLibrary *self) {
  return self->writeDataBlobs();
}

//  bool RCCResourceLibrary::writeDataNames()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18RCCResourceLibrary14writeDataNamesEv(
    RCCResourceLibrary *self) {
  return self->writeDataNames();
}

//  bool RCCResourceLibrary::writeDataStructure()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18RCCResourceLibrary18writeDataStructureEv(
    RCCResourceLibrary *self) {
  return self->writeDataStructure();
}

//  bool RCCResourceLibrary::writeInitializer()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18RCCResourceLibrary16writeInitializerEv(
    RCCResourceLibrary *self) {
  return self->writeInitializer();
}

//  void RCCResourceLibrary::writeHex(quint8 number)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary8writeHexEh(
    RCCResourceLibrary *self,
    quint8 number) {
  self->writeHex(number);
}

//  void RCCResourceLibrary::write2HexDigits(quint8 number)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary15write2HexDigitsEh(
    RCCResourceLibrary *self,
    quint8 number) {
  self->write2HexDigits(number);
}

//  void RCCResourceLibrary::writeNumber2(quint16 number)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary12writeNumber2Et(
    RCCResourceLibrary *self,
    quint16 number) {
  self->writeNumber2(number);
}

//  void RCCResourceLibrary::writeNumber4(quint32 number)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary12writeNumber4Ej(
    RCCResourceLibrary *self,
    quint32 number) {
  self->writeNumber4(number);
}

//  void RCCResourceLibrary::writeNumber8(quint64 number)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary12writeNumber8Ey(
    RCCResourceLibrary *self,
    quint64 number) {
  self->writeNumber8(number);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  RCCResourceLibrary::~RCCResourceLibrary()
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibraryD1Ev(RCCResourceLibrary *self) {
  delete self;
}

//  ResourceDataFileMap RCCResourceLibrary::resourceDataFileMap() const
extern "C" Q_DECL_EXPORT
RCCResourceLibrary::ResourceDataFileMap *ritual_ZNK18RCCResourceLibrary19resourceDataFileMapEv(
    const RCCResourceLibrary *self) {
  return new RCCResourceLibrary::ResourceDataFileMap(
      self->resourceDataFileMap());
}

//  reads the data member const Strings RCCResourceLibrary::m_strings
extern "C" Q_DECL_EXPORT
RCCResourceLibrary::Strings *ritual_get_18RCCResourceLibrary9m_strings(
    RCCResourceLibrary *self) {
  return new RCCResourceLibrary::Strings(self->m_strings);
}

//  a RCCResourceLibrary::ResourceDataFileMap a ritual of RCCResourceLibrary
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_RCCResourceLibrary__RCCResourceLibrary_ResourceDataFileMap(
    RCCResourceLibrary::ResourceDataFileMap *self) {
  delete self;
}
